# MarketVIX A-Share Close

在 Cursor 中查 A 股股票代码、数据更新日期和最近一个交易日的收盘概况。三项查询免费，无需账号或 API Key。需要本机 Python 3.8 或以上版本，并允许访问 `https://marketvix.org`。

| 可查询的数据 | 在 Cursor 中试问 |
| --- | --- |
| 数据更新日期，包括行情、收盘复盘、融资融券、个股估值、债券曲线和指数估值 | MarketVIX 的行情和融资融券数据分别更新到哪一天？ |
| 按中文名称或代码查找 A 股，返回证券代码、名称和交易日期 | 贵州茅台的证券代码是什么？ |
| 最近收盘的指数点位、涨跌幅，以及上涨家数、下跌家数和上涨比例 | 最近一个交易日 A 股涨跌家数各是多少？沪深 300 怎么走？ |

## 十分钟体验 · 用 MCP 查盘后隐波差

中证 1000 的隐含波动率比沪深 300 高还是低？用 Node.js 22 或更高版本，在仓库根目录运行[免费示例](examples/marketvix-pulse/)。无需安装 Cursor、Python 或其他依赖。

```sh
node examples/marketvix-pulse/free-pulse.mjs
```

脚本会确认最新复盘日，检索 `600519`，再查询该日的沪深 300 年化隐含波动率和大小盘隐波差。用输出的交易日核对[专题读数](https://marketvix.org/topics/size-spread?src=github)。也可以按[接入说明](https://marketvix.org/agents?src=github)在 MCP 客户端中查询。

## English

Use this Cursor skill to check publication dates, find A-share stocks by name or ticker, and read closing index moves and market breadth. All three queries are free. They require Python 3.8+ and access to `marketvix.org`. No account or API key is required. Results carry the latest published trading or snapshot date.

Ask Cursor “How many A-shares rose or fell at the latest close?” or run the bundled commands from the repository root.

```sh
python skills/a-share-close/scripts/query.py status
python skills/a-share-close/scripts/query.py stock-search 600519
python skills/a-share-close/scripts/query.py pulse
```

MarketVIX publishes the data and provides the project logo. The plugin code and documentation use the [MIT License](LICENSE).
