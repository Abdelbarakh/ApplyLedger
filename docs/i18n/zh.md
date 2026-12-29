# ApplyLedger

开发中 · 存档版本

使用只读 Gmail 或 MBOX 导入邮件，并通过本地 SQLite 记录和 Excel 报告整理。

## 问题
申请进度可能淹没在多个邮件会话和账号中。

## 方案
基于规则的分类和去重生成 Excel 报表，无需云端邮件数据库。

## 验证
7 项原始测试通过，合成数据 Excel 导出成功。Gmail 和 Windows 尚未验证。

## 本地操作指南
安装依赖并运行合成数据演示，无需真实邮件。

`python -m pip install -r requirements.txt`

`python tracker.py demo`

## 限制与路线图
恢复较新的本地版本，验证 OAuth、Windows 和分类效果。不宣称可用于生产环境。
