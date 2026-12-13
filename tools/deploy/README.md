# 部署：源目录 → MOD 文件夹

> 何时读：开工前检查、交付部署、读 error.log 前确认版本。不必读：只读分析。

工具在源目录，受 Git 管理：最外层 `deploy.bat`（入口），`deploy/deploy.ps1`（实现），`deploy/deploy-whitelist.txt`（哪些文件部署）。双击 `deploy.bat` 出菜单；代理用命令行参数：

| 命令 | 做什么 |
|---|---|
| `deploy.bat check` | 只核对 MOD 文件夹与源目录的 `nesnd_deploy_version.txt`、源目录 `update_record.json` 最后一条记录。一致时退出码 0，否则 1。开工前检查用它 |
| `deploy.bat preview` | 只列出将删除、将复制、不部署和存疑的文件及版本号检查结果，不改任何文件 |
| `deploy.bat deploy` | 按固定顺序：源目录完整 → 目标路径逐字等于 MOD 文件夹 → 三个版本号一致 → 清空 MOD 文件夹 → 按白名单复制 → 逐文件核对 SHA-256 与 `.metadata` → 生成新版本号写两边并追加记录。任何一步失败都停止，并说明 MOD 文件夹处于什么状态、怎样重跑 |
| `deploy.bat force` | 版本号不一致时，在你输入 `DELETE` 后仍然部署。只在用户明确指示时使用 |

- 游戏开着还是关着，对部署没有影响（作者 2026-12-13）。任务做完就直接部署，不查游戏进程，不问作者，交付说明里也不提游戏开关。脚本开头列出的游戏进程不用管。
- 部署只读源目录，不改源目录里的任何文件（版本号文件与 `update_record.json` 除外，二者已列入 `.git/info/exclude`）。
- 部署不提交。`check` 和 `deploy` 结束时都会列出源目录里尚未提交到 Git 的文件，并标出哪些已经原样在 MOD 文件夹里（已部署、未提交）；`update_record.json` 的每条记录带 `uncommitted_files`（2026-11-20 起）。它只提醒，不因未提交而停止。任务做完并部署后提交本任务的文件，规矩见源目录 `AGENTS.md`「提交」一节；提醒要原样转告作者。
- 白名单的唯一标准是游戏或启动器加载本 MOD 时会不会读取。新增一种文件类型，先确认会被读取，再加 `include`；判断不了的写 `doubt`，不部署。
- 每次预览和部署的完整清单写在 `WORK/reports/deploy-logs/`。
- 读 error.log 前先跑 `check`，记下当时的部署版本号，报告里写明日志对应哪个版本号。

## 贴吧周更版（百度网盘）

作者在百度贴吧、百度网盘发的本地安装包，与创意工坊版分开发。往例：0.2.0（11-14）、0.3.0（11-20）、0.3.5（12-04）、0.3.7（12-10），都在 `D:/BaiduNetdiskDownload/NESND-release-<UTC 时间>Z/`。打包只在作者要求时做，不上传（上传由作者自己来）。

1. **先定版本号**。版本号是源目录 `.metadata/metadata.json` 的 `version`（代号写在提交说明里，如「黄浦江-v3」）。作者没改过的，先在源目录改、部署、提交，再打包；打包脚本不改 metadata。
2. **开工检查**：`deploy.bat check` 三处一致。包的来源就是 MOD 文件夹，所以 MOD 文件夹必须是最新部署。
3. **打包**：

   ```
   python -I tools/deploy/pack_tieba.py --version 0.3.7 --codename 黄浦江-v3 --record WORK/reports/<日期>-tieba-<版本>/pack-and-verify.txt
   ```

   - 来源核对：三个部署版本号一致；MOD 文件夹每个文件与源目录同名文件逐字相同；包内文件都已提交；metadata 的 version 等于 `--version`。任一不过即停，不建输出目录。
   - 输出：新建 `D:/BaiduNetdiskDownload/NESND-release-<UTC>Z/`，内有 MOD 文件夹副本（去掉 `nesnd_deploy_version.txt`）、`NESND-本地安装说明.md` 和 `万众之朝贴吧周更版-<版本>-Windows-<YYYY.MM.DD>.zip`。zip 根目录只有说明与 MOD 文件夹，没有目录条目，全部 DEFLATED。旧的输出目录不动。
   - 说明由同目录 `tieba_install_guide.md` 生成，只替换两处：第 3 行版本行（`MOD 版本 **<版本>「<代号>」Beta**，贴吧周更版 **<日期>**，适配《Victoria 3》**<游戏版本>**。`），末句存档提示（默认「<上一版> 的存档不能继续游玩本版，请新开一局。」，可用 `--save-note` 改）。正文是作者定过的措辞，改模板要作者同意；`--stage ""` 去掉 Beta 字样。
   - 验证：MOD 文件夹打包前后不变；输出副本 = MOD 文件夹去掉版本号文件；zip 每条 SHA-256 与输出目录一致；包内 metadata 版本对；中文文件名带 UTF-8 标记。最后列出与上一版 zip 相比新增、删去和内容改动（按 CRC）的文件。同一版本号当天重打时，上一版就是当天早些的那个包；末句默认会写成同版本号，要用 `--save-note` 沿用原句。
   - PowerShell 控制台把中文输出显示成乱码，看 `--record` 记录文件。解压工具或控制台里说明文件名显示乱码，是按 GBK 显示的问题，包本身没错。
4. **交付**：告诉作者 zip 路径、大小、条数，不报、也不另做与上一版的对比，脚本记录里自带的对比留在记录文件里即可（作者 2026-12-10：「打包就完事了」）；源目录没有改动就不需要提交。会话日志写一行，记录位置写 `--record` 的路径。
