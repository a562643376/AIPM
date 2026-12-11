# AIPM V5.7 技术增强与验收标准

本版为离线候选工程。保留 V5.6 的 421 个页面、342 份内容、337 篇文章正文、原 URL、TDK、Schema 和索引候选策略。不得直接将候选 dist 部署为正式站点。

## SEO/GEO
- 图片 XML sitemap 使用标准 image 命名空间，仅为已有真实图片输出 image:loc；无原始图片的文章继续使用通用品牌分享图，不生成伪造配图。真实配图文章生成适配 1200×630 的分享图。增加 OG 图片类型和 Apple touch icon。
- 站长验证：`AIPM_GOOGLE_VERIFICATION`、`AIPM_BAIDU_VERIFICATION`、`AIPM_BING_VERIFICATION`，仅在 release 输出。实际值来自站长平台。
- 主 LLMs.txt、分路径索引及原始 Markdown 保持原口径；JSON 使用紧凑序列化。公开索引明确 candidate/published 和 archive_noindex/self_canonical。关系分片位于 data/relations-by-id/，避免查询一个实体时加载完整关系图。
- `data/index-manifest.json` 记录每个可索引规范 HTML 的 SHA256。IndexNow 在正式部署前捕获旧 manifest，部署后核对新 manifest 及公钥验证文件，按新增、修改、移除计算提交范围。首次发布需显式启用 `AIPM_INDEXNOW_INITIAL=true`，公钥由站点所有者提供 `AIPM_INDEXNOW_KEY`。未确认的 404、非 release manifest、验证文件异常均不得自动提交。成功通知不等同收录。
- 百度：`python scripts/baidu_submit.py` 只生成 URL 台账，候选文件明确标识不得提交。正式发布后，使用平台提供的 `AIPM_BAIDU_SITE`、`AIPM_BAIDU_TOKEN` 与实际额度，例如 `python scripts/baidu_submit.py --previous reports/previous-release.json --limit 20 --submit`；不向 Google Indexing API 提交普通文章。百度自动提交需要在实际站长后台确认额度，token 仅存在环境变量/Secrets 中。
- 1249 个去重外部 HTTP(S) 链接形成台账；可选 `python scripts/check_external_links.py --limit 30`。HEAD 403/429、重定向及网络故障均不直接视为死链。实际网络验证需要人工确认。
- 根域名 robots、服务器重定向、HTTP headers、压缩及非 HTML 资源索引控制仍属托管层要求。根目录部署与 GitHub 项目子路径必须区分。

## WebMCP
- 18 个既有只读工具；`document.modelContext.registerTool` 特性检测。可选 outputSchema，旧版注册失败时移除该属性再尝试；未支持 API 的浏览器保持原 HTML 阅读。
- 统一返回 `{ok:true,data:...}` 或 `{ok:false,error:{code,message}}`；分页结果包含 items,total,offset,limit,next_offset。代码定义每个工具的输出结构。所有返回数据来自同源公开静态 JSON；不访问任意路径或用户传入 URL，不携带凭据，不跟随重定向。
- 分页上限 30；合法 ID 白名单格式及已存在记录校验；超时 8 秒、取消信号、最多 64 项缓存、返回 JSON 字符数上限 180000。读取错误不泄露内部异常。资料内容属于不可信输入，不能视作工具指令。
- `node tests/webmcp-test.cjs` 后执行 `python scripts/check_webmcp_output.py`，验证全站内容及实体读取、关联、引用、事实、版本、异常、取消及兼容降级。结果为模拟 API 测试；浏览器原生 API 仍需支持版本/HTTPS/实际 Agent 环境复验。

## 性能与无障碍
- 每页 HTML 原始字节目标≤150000；CSS gzip≤40KB，每个 JS gzip≤30KB；压缩量为本地估算，不代表服务器实际编码。正文无需 JS 加载，不增加外部字体或动态搜索。
- 全站检查：语言、唯一 main、跳转正文、导航名称、按钮/链接可访问名称、图片 alt、表头 scope、dialog 名称及 ARIA 引用。空原始标题保留锚点但隐藏并移出目录。键盘可用、对比度抽样、浏览器布局与脚本错误检查。
- `python scripts/browser_tech_v57.py`：Chromium 内联生成页面及本地资源，14 个代表页面×两种宽度；无网络传输测量。WCAG AA 需人工/辅助技术验收，Lighthouse 与 Core Web Vitals 需上线后实测。

## 自动化
- `python -m pip install -r requirements.txt -r requirements-test.txt`
- `python -m playwright install --with-deps chromium`（已安装 Chromium 时可使用 `AIPM_CHROMIUM` 指定路径）
- `python scripts/quality_gate.py --browser`：一次构建，依次基础检查、P0、Schema、知识回归、V5.7 专项、JS、WebMCP、输出 Schema、IndexNow 单元测试、浏览器检查。任一非零退出阻断。CI workflow push/PR 自动候选检查，不发布站点。部署 workflow 仍为显式手动触发，需 `AIPM_OPERATOR_NAME`、`AIPM_PUBLICATION_APPROVED=true`、逐篇审核状态及实际公开日期，严禁将拟发布日期视为实际发布日期。
- 报告目录保留三个必要回归夹具，其他过程台账不进入默认 Git 跟踪范围。批准的新内容/合法修订应同步更新对应回归基线及版本记录。正式部署前依然需核对隐私、转载权限、运营主体和正式域名。不要将候选资料提交到公开仓库。

## 技术依据
- https://developer.chrome.com/docs/ai/webmcp/updates
- https://developer.chrome.com/docs/modern-web-guidance/guides/webmcp/agentic-javascript-tools
- https://www.indexnow.org/documentation
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps
- https://ziyuan.baidu.com/college/courseinfo?id=267&page=2
- https://developers.google.com/search/apis/indexing-api/v3/quickstart
- https://web.dev/articles/vitals
