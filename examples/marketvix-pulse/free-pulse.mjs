// Node.js 22+ • Run with: node free-pulse.mjs
// Uses only public MarketVIX data. No dependencies, credentials or payment.
import assert from 'node:assert/strict';

const endpoint = 'https://marketvix.org/mcp';
const free = new Set(['get_market_status', 'search_a_share_stock', 'get_market_pulse_preview']);
const headers = { 'Content-Type': 'application/json', Accept: 'application/json, text/event-stream' };
const started = Date.now();
let id = 0;

async function rpc(method, params = {}) {
  const notification = method === 'notifications/initialized';
  const request = { jsonrpc: '2.0', method, params };
  if (!notification) request.id = ++id;
  const res = await fetch(endpoint, {
    method: 'POST', headers, body: JSON.stringify(request),
    redirect: 'error', signal: AbortSignal.timeout(20000),
  });
  if (res.status === 429) {
    const wait = res.headers.get('Retry-After');
    throw new Error(wait ? 'HTTP 429, Retry-After ' + wait : 'HTTP 429');
  }
  if (!res.ok) throw new Error('HTTP ' + res.status);
  if (notification) return;
  const reply = await res.json();
  assert.equal(reply.jsonrpc, '2.0');
  assert.equal(reply.id, request.id);
  if (reply.error) throw new Error('JSON-RPC ' + reply.error.code);
  return reply.result;
}

async function call(name, args = {}) {
  assert(free.has(name));
  const result = await rpc('tools/call', { name, arguments: args });
  const text = result.content.find(item => item.type === 'text')?.text;
  if (result.isError || !text) throw new Error(name + ' 调用失败');
  const body = JSON.parse(text);
  if (body.ok !== true) throw new Error(body.code || name + ' 未返回有效数据');
  return body;
}

function display(value, unit) {
  return Number.isFinite(value) ? value.toFixed(2) + unit : '当日读数未确认';
}

try {
  const protocolVersion = '2025-06-18';
  const init = await rpc('initialize', {
    protocolVersion, capabilities: {},
    clientInfo: { name: 'marketvix-quickstart', version: '1.0.0' },
  });
  assert.equal(init.protocolVersion, protocolVersion);
  headers['MCP-Protocol-Version'] = init.protocolVersion;
  await rpc('notifications/initialized');

  const names = (await rpc('tools/list')).tools.map(tool => tool.name);
  assert([...free].every(name => names.includes(name)), '免费工具清单不完整');
  console.log('服务版本', init.serverInfo.version, '工具数', names.length);
  console.log('可用工具', names.join('、'));

  const status = await call('get_market_status');
  const date = status.as_of.close_review_date;
  assert.match(date, /^\d{4}-\d{2}-\d{2}$/);
  console.log('首个免费调用成功，用时', Date.now() - started, '毫秒。复盘日', date);

  const search = await call('search_a_share_stock', { query: '600519' });
  const stock = search.matches.find(item => item.stock_id === '600519.SH');
  assert(stock, '未检索到 600519.SH');
  console.log('检索匹配', stock.stock_id);

  const pulse = await call('get_market_pulse_preview', { date });
  assert.equal(pulse.trade_date, date, '摘要日期与复盘日期不一致');
  console.log('沪深 300 年化隐波', display(pulse.hs300_iv_pct, '%'));
  console.log('中证 1000 减沪深 300 隐波差', display(pulse.mo_minus_io_iv_pp, ' 个百分点'));
  console.log('日频盘后，仅供研究。');
} catch (error) {
  console.error('查询停止。', error.message);
  process.exitCode = 1;
}
