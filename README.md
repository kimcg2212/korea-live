# korea-live

韩国直播源 IPTV 播放列表。自动从源站拉取频道数据，转换为标准 M3U 格式，并定时更新到本仓库。

## 播放列表

| 项目 | 内容 |
|------|------|
| 直链 | https://raw.githubusercontent.com/kimcg2212/korea-live/main/korea-live.m3u |
| 更新频率 | 约每 15 分钟 |
| 格式 | M3U（支持 VLC / IPTV 播放器） |

在支持 M3U 的播放器中，直接添加上方直链即可使用。

## 文件说明

| 文件 | 说明 |
|------|------|
| `korea-live.m3u` | 自动生成的播放列表 |
| `convert.py` | 将源站 JSON 转换为 M3U 的脚本 |
| `.github/workflows/update.yml` | GitHub Actions 定时更新工作流 |

## 工作原理

1. `convert.py` 从源站拉取 JSON 频道列表
2. 解析频道名称、分组、Logo、播放地址及请求头（User-Agent / Cookie）
3. 生成标准 M3U 文件并写入仓库
4. GitHub Actions 按计划自动执行上述流程并提交更新

## 手动更新

1. 打开仓库的 [Actions](https://github.com/kimcg2212/korea-live/actions) 页面
2. 选择 **Update IPTV playlist**
3. 点击 **Run workflow**

也可在本地运行：

    python convert.py

## 本地开发

    git clone https://github.com/kimcg2212/korea-live.git
    cd korea-live
    python convert.py

成功后会在当前目录生成 / 更新 `korea-live.m3u`。

## 注意事项

- 播放列表依赖外部源站，源站不可用时本次更新会失败，并保留上一次成功的 M3U 文件
- 部分频道可能需要特定的 User-Agent 或 Cookie 才能正常播放
- 本仓库仅做格式转换与同步，不提供流媒体服务本身

## License

本仓库代码以 MIT 协议开源（如需可自行补充 LICENSE 文件）。播放源内容版权归原权利方所有。
