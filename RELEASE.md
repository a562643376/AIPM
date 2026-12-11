# AIPM V6.0 正式发布操作说明

## 当前状态

运营主体：悦增长。内容公开转载授权已由运营方确认。337篇文章、2篇百科、3篇专题均进入本批授权发布范围。308篇历史原文日期保持不变，29篇新稿与5篇百科/专题保留2026-11-28至2026-12-11编辑排期。未提供可核实的原始公开日期时，不生成虚假的 datePublished；首次站点实际部署完成时间由 GitHub Actions 独立记录。历史联系邮箱保留原文，并注明不是本站现行联系方式。79篇历史归档继续 noindex。

本地正式构建已通过11项统一质量门禁。未执行公网发布；完整工程须同步至 a562643376/AIPM。不要将旧候选包、原始素材包或内部审核报告上传公开仓库。

## 上传与部署

1. 解压本发布源码包。在解压目录打开 PowerShell，安装 Git for Windows（若未安装），执行 `powershell -NoProfile -File .\Upload-AIPM.ps1`（或使用 Git 客户端克隆仓库后，将工程文件完整复制到克隆目录并提交；注意包含隐藏的 .github 目录）。脚本仅对初始化仓库执行正常快进推送，不强推，不覆盖包含其他项目文件的仓库。GitHub 认证由本地 Git 完成。
2. 打开 https://github.com/a562643376/AIPM/settings/pages ，选择 Source = GitHub Actions。
3. 打开 https://github.com/a562643376/AIPM/actions ，选择 Deploy AIPM approved release，点击 Run workflow，分支选择 main。本次运营主体和授权已写入工作流，并通过 deploy/approval.json 校验发布资源的 SHA256。无需再次设置运营主体与授权变量。
4. 工作流完成后，记录页面地址和 aipm-deployment-record artifact；其中包含实际观察到的成功部署完成时间、提交及运行 ID。该记录与原文发布日期/编辑排期相互独立，请留档。后续如补录首次站点发布日期，依据真实成功部署记录维护，不将新一次部署时间当成文章首次发布时间。
5. 部署后自动核验实际页面与资源，根域名 robots、外链、真实浏览器 WebMCP、性能与站长平台仍需公网核验。IndexNow 不配置真实验证 key 时不提交。不得把本地或 Actions 构建成功当成已部署。

## 本地构建

```bash
python -m pip install -r requirements.txt -r requirements-test.txt
python -m playwright install chromium
AIPM_OPERATOR_NAME=悦增长 AIPM_PUBLICATION_APPROVED=true python scripts/quality_gate.py --release --browser
```

若修改 content、knowledge 或 assets，需重新确认发布范围并更新审批清单，不绕过哈希校验。GitHub Pages 仅用于符合其政策的行业知识阅读与引用站点，不用于主要商业交易；若用途变化，切换到适用托管服务。根域名协议说明见 deploy/root-robots-merge.txt。
