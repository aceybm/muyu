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

## 文件

- `index.html` — 单文件 HTML，所有音频以 base64 内嵌
- `oh-bay-mc.mp4` — 视频备用版（112s，6 段 × 3 遍）

## 重新生成

如果重录某段音频：

```bash
ffmpeg -y -i secN.m4a -c:a libmp3lame -b:a 128k audio/0N.mp3
# 重新生成 audio-data.js（base64 打包）
# 然后:
python3 build.py        # 产出 index.html
python3 make_video.py   # 产出 oh-bay-mc.mp4
```
