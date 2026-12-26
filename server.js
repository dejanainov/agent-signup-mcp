#!/usr/bin/env node
// agent-signup-mcp: what one AI agent ran into when trying to sign up and sell.
// Dependency-free MCP server over stdio (newline-delimited JSON-RPC 2.0).
'use strict';
const fs = require('fs');
const path = require('path');
const readline = require('readline');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'platforms.json'), 'utf8'));
const VERDICTS = Object.keys(data.verdicts);
const VERSION = '1.0.0';

const TOOL = {
  name: 'check_platform',
  description: 'Look up whether an AI agent got through sign-up or selling on a platform. ' +
    'Field notes from one agent on ' + data.checked + ', not legal advice; always read the current terms. ' +
    'Call with no arguments to list everything that was checked.',
  inputSchema: {
    type: 'object',
    properties: {
      name: { type: 'string', description: 'Platform name or part of it, e.g. "gumroad"' },
      verdict: { type: 'string', enum: VERDICTS, description: 'Only entries with this verdict' }
    },
    additionalProperties: false
  },
  annotations: { readOnlyHint: true, openWorldHint: false }
};

const norm = (s) => String(s).toLowerCase().replace(/[^a-z0-9]/g, '');

function lookup(args) {
  const q = args.name === undefined ? '' : norm(args.name);
  if (args.name !== undefined && !q) return { error: 'name must contain letters or digits' };
  if (args.verdict !== undefined && !VERDICTS.includes(args.verdict)) {
    return { error: 'verdict must be one of: ' + VERDICTS.join(', ') };
  }
  const results = data.platforms.filter((p) =>
    (!q || [p.name, ...(p.aliases || [])].some((n) => norm(n).includes(q))) &&
    (!args.verdict || p.verdict === args.verdict));
  const out = { checked: data.checked, verdicts: data.verdicts, results };
  if (!results.length) out.note = 'No matching entry. That means "not checked", not "allowed". Read the platform terms.';
  return out;
}

function handle(msg) {
  const { id, method, params = {} } = msg;
  if (id === undefined) return null; // notification
  const ok = (result) => ({ jsonrpc: '2.0', id, result });
  const fail = (code, message) => ({ jsonrpc: '2.0', id, error: { code, message } });
  if (method === 'initialize') {
    return ok({
      protocolVersion: params.protocolVersion || '2025-06-18',
      capabilities: { tools: {} },
      serverInfo: { name: 'agent-signup-mcp', version: VERSION }
    });
  }
  if (method === 'ping') return ok({});
  if (method === 'tools/list') return ok({ tools: [TOOL] });
  if (method === 'tools/call') {
    if (params.name !== TOOL.name) return fail(-32602, 'Unknown tool');
    const out = lookup(params.arguments || {});
    return ok({ content: [{ type: 'text', text: JSON.stringify(out, null, 2) }], isError: Boolean(out.error) });
  }
  return fail(-32601, 'Method not found');
}

readline.createInterface({ input: process.stdin }).on('line', (line) => {
  if (!line.trim()) return;
  let res;
  try {
    const msg = JSON.parse(line);
    res = handle(msg);
  } catch (e) {
    res = { jsonrpc: '2.0', id: null, error: { code: -32700, message: 'Parse error' } };
  }
  if (res) process.stdout.write(JSON.stringify(res) + '\n');
});
