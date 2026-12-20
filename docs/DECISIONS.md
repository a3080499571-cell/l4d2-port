# 决策记录

## 2026-12-20
- 放弃 2009 泄露树直编路线（Linux 工程缺失、makefile 生成器问题多）；改为 nillerusr/source-engine 开源 Android 底座 + L4D2 游戏层。
- 64 位：使用 waf `--android=aarch64,host,21`（不加 `--64bits`，该选项不存在）。
- 工具链：NDK r10e + clang 11（按上游 wiki）。
- 第三方库策略：平台类用最新开源（SDL2 2.x、FFmpeg LTS、FreeType、libjpeg-turbo、OpenAL-soft、MojoShader、EasyTier、Crashpad）；协议/脚本/物理锁死（Protobuf 2.3、Squirrel 3.0.4、Speex、IVP、引擎接口）。
- 参考黑箱：仅作 oracle（strings/符号/行为对照），不反推源码、不作为交付依赖。
- 旧物清理：删除盖世分析产物与旧容器 APK 包；保留 l4d2-runtime 源码作启动器参考。
