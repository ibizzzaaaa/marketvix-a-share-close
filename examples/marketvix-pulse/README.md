# 十分钟查到第一份 A 股盘后摘要

用三个免费 MCP 工具查日期、找股票、读市场数据。只需 Node.js 22 或以上版本和能访问 `marketvix.org` 的网络。无需账号、密钥或第三方依赖，示例不会创建订单。

## 运行示例

在仓库根目录运行以下命令。若单独下载了 [free-pulse.mjs](free-pulse.mjs)，在文件所在目录运行 `node free-pulse.mjs`。

```sh
node examples/marketvix-pulse/free-pulse.mjs
```

使用 MCP 客户端时，按[接入说明](https://marketvix.org/agents?src=github)连接 `https://marketvix.org/mcp`，选择 Streamable HTTP。依次调用下列工具即可复现。

| 步骤 | 工具和参数 | 核对结果 |
| --- | --- | --- |
| 查复盘日 | `get_market_status`，无参数 | 记下 `as_of.close_review_date`，周末或节假日可能早于今天 |
| 找股票 | `search_a_share_stock`，传入 `{"query":"600519"}` | 匹配结果中应有 `600519.SH` |
| 读盘后摘要 | `get_market_pulse_preview`，将 `date` 设为第一步的复盘日 | 返回的 `trade_date` 应与第一步一致 |

## 核对同一天的读数

- `hs300_iv_pct` 表示沪深 300 年化隐含波动率，单位为 %。
- `mo_minus_io_iv_pp` 表示中证 1000 减去沪深 300 的隐含波动率，单位为百分点。正值表示中证 1000 更高，负值表示沪深 300 更高。

打开[大小盘隐波差专题](https://marketvix.org/topics/size-spread?src=github)，先核对交易日，再比较数值。若某项读数未确认，请保留缺失状态。

## 也可以用 REST 复查

打开[接入页](https://marketvix.org/agents?src=github)，选择「OpenAPI / REST」并复制 curl 命令。下图展示的是 REST 入口，图中日期仅作示例，实际复盘日以查询结果为准。

![MarketVIX 接入页的免费 REST 查询示例](growth-agents-rest-tutorial.png)

## 查询遇到问题

遇到超时先检查网络和服务地址。收到 HTTP 429 时稍后重试。若提示登录、授权或付款，请停止并核对所选工具是否在上表中。

数据为日频盘后观察，仅供研究。
