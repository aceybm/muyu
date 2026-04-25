# OH Bay 跟我读

7 岁孩子的英文跟读练习页（Minecraft 像素方块主题）。

## 在线播放

打开 → **https://aceybm.github.io/muyu/**

iPhone 用 Safari 打开效果最佳。

## 交互

- 点卡片正文 → 听 1 遍（点读）
- 点 ▶ → 练 3 遍（每遍间隔 1 秒）
- 顶部"全部朗读" → 6 张连放
- 底部 6 颗 ♥ 跟读完成进度（按天重置）

## 目录结构

- `index.html` — 单文件 HTML（部署入口），所有音频以 base64 内嵌
- `oh-bay-mc.mp4` — 视频备用版（112s，6 段 × 3 遍）
- `src/audio/` — 编码后的 mp3（构建输入）
- `src/audio-data.js` — base64 打包的音频数据
- `src/fonts/` — 像素字体（gitignored，本地保存）
- `scripts/` — 构建脚本
- `raw/` — 原始 m4a 录音
- `docs/` — 设计文档与 prompt
- `archive/` — 历史 HTML 版本
- `video_build/` — 视频中间产物（gitignored）

## 重新生成

如果重录某段音频：

```bash
ffmpeg -y -i raw/secN.m4a -c:a libmp3lame -b:a 128k src/audio/0N.mp3
# 重新生成 src/audio-data.js（base64 打包）
# 然后:
python3 scripts/build.py        # 产出 index.html
python3 scripts/make_video.py   # 产出 oh-bay-mc.mp4
```
