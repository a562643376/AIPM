# AIPM · AI产品经理说 V6.0

运营主体：悦增长。文章作者：言e实验室；转载自言e实验室。运营方已确认公开转载授权和继续部署。

本工程包含337篇文章、2篇百科、3篇专题。纯静态，无后台、登录或站内搜索。历史原文日期保留；新稿排期仍为排期，真实站点发布时间在成功部署后另行记录。79篇历史归档保持 noindex。

## 发布

仓库设置 → Pages → Source 选择 GitHub Actions；Actions → Deploy AIPM approved release → Run workflow。发布流程验证 deploy/approval.json 哈希清单、执行11项质量门禁、部署后记录实际部署完成时间并核对公网。

未确认真实部署之前，不对外宣称已上线。部署后下载 aipm-deployment-record artifact 留档。根域名 robots.txt、外链、原生 WebMCP、站长平台及实际性能需另行验收。若修改知识正文、数据或媒体，重新审核并更新审批哈希清单。


## 公众号配图

历史文章配图以校验固定的分包保存在本仓库GitHub Release `wechat-media-2026-12-12`，构建时迁入站内 `assets/wechat/`。首次本地构建前安装并登录GitHub CLI，执行 `python scripts/fetch_wechat_media.py`；GitHub Actions会自动恢复并校验所有文件。清单见 `deploy/wechat-media-bundles.json` 和 `reports/wechat-media-manifest.json`。正文图片不依赖微信公众号外链，动图保留原始文件，静态图转为WebP，原始资料哈希保留在清单中。
