# OH Bay 跟读练习 — Minecraft 主题版（Claude Design Prompt）

> 把这一整段直接粘进 Claude Design。声源用我自己录制的 `oh bay audio.m4a`（不再用 Web Speech API），整体换成《我的世界》像素方块视觉。

---

## Prompt（直接复制）

帮我做一个**手机端**的英文跟读练习页面，给 7 岁孩子用。**主题：Minecraft（我的世界）**。打开即用，不需要登录，纯前端 HTML 单文件。

---

### 【声音源头】⚠️ 关键变更

**不要用 Web Speech API**。声源是用户预先录好的真人音频，6 段 mp3 已编码成 base64 data URI 放在 `audio-data.js` 里（与本 prompt 一起附给你）：

```js
// audio-data.js 的结构
const AUDIO_DATA = [
  "data:audio/mpeg;base64,...",  // [0] 卡片1: Hi! I'm Mu Yushu. I'm in Class 4, Grade 1.       (5.31s)
  "data:audio/mpeg;base64,...",  // [1] 卡片2: Today, come to OH Bay with me!                    (2.75s)
  "data:audio/mpeg;base64,...",  // [2] 卡片3: OH Bay is in Shenzhen... up, up, up — so high!    (8.55s)
  "data:audio/mpeg;base64,...",  // [3] 卡片4: I come here with Mom and Dad... Yum, yum, yum!    (6.42s)
  "data:audio/mpeg;base64,...",  // [4] 卡片5: At night, the lights go on. Red, yellow, blue...  (4.88s)
  "data:audio/mpeg;base64,...",  // [5] 卡片6: I love OH Bay! Come and see. Bye-bye!             (3.77s)
];
```

#### ⚠️ 关键打包要求

最终输出必须是**单个 HTML 文件**——把 `audio-data.js` 的全部内容（包括 6 个完整的 base64 字符串）**原样内嵌**进 HTML 的 `<script>` 标签里。**不要省略**、**不要用占位符**、**不要改成相对路径**。这样我可以 AirDrop / 发微信单文件给孩子的手机直接打开。

#### 实现要点

每张卡片对应一个 `<audio>` 元素，src 用 `AUDIO_DATA[N-1]`（第 1 张卡片用 `AUDIO_DATA[0]`，以此类推）。

点击卡片播放按钮：
1. `audio.currentTime = 0; audio.play();`
2. 默认连续播放 **3 遍**，每遍之间 sleep 1 秒（让孩子跟读）。监听 `ended` 事件触发下一遍
3. 播放期间按钮变 ⏸️，再次点击立刻 pause 并复位
4. 当前播放的卡片高亮放大、其它卡片变灰
5. 一张卡片 3 遍播完 → 在 localStorage 里记录该卡片"今日已读"

> ⚠️ **不要用 Web Audio API 调 playbackRate**——会变调，对 7 岁孩子听感不好。如果真要"慢速"按钮，给 0.85x / 1.0x（默认）/ 1.15x 三档，并明确这会让真人声音失真，建议家长慎用。

#### 单词高亮

**不再使用 onboundary 单词级回调**（因为现在不是合成语音）。改为：

- 朗读期间整张卡片的边框做"扫光"动画（一道高光从左滑到右），与音频时长匹配
- 当前正在播的卡片：边框做出 Minecraft 风的"挖掘进度条"效果（底部一条像素条慢慢填满）
- 句中的关键彩色词依然按下面的 CSS 静态规则上色（不依赖音频回调）

---

### 【Minecraft 主题视觉】⚠️ 重写

抛弃之前的"暖米色 + 圆润 Fredoka"绘本风。整页改成像素方块美学。

#### 配色（Minecraft 经典色板）

```css
--mc-grass-top:    #5DBB52;  /* 草方块顶面 */
--mc-grass-side:   #8B5A2B;  /* 草方块侧面泥土 */
--mc-dirt:         #8B5A2B;
--mc-stone:        #7F7F7F;
--mc-cobble-dark:  #5C5C5C;
--mc-diamond:      #4FE3D2;  /* 钻石青 */
--mc-redstone:     #C92D2D;  /* 红石红 */
--mc-gold:         #F9C846;  /* 金块/经验球 */
--mc-lapis:        #2C5BA0;  /* 青金石蓝 */
--mc-tnt:          #D63A1F;
--mc-sky:          #87CEEB;  /* 白天天空 */
--mc-sky-night:    #0B1A3A;  /* 夜晚天空（卡片 5 用） */
--mc-text:         #FFFFFF;  /* 像素白字 */
--mc-text-shadow:  #3F3F3F;  /* Minecraft 标志性的 1px 偏移黑影 */
```

#### 字体

- 主字体：**"Press Start 2P"**（Google Fonts，免费）—— Minecraft 的官方字体没法直接用，这个是最接近的像素字体
- 副字体：**"VT323"**（Google Fonts）—— 用于较长句子（Press Start 2P 在小字号下太挤）
- **每个字都加 1px 偏移的深色阴影**：`text-shadow: 2px 2px 0 var(--mc-text-shadow);` —— Minecraft 标志性效果
- **禁止抗锯齿**：`image-rendering: pixelated; -webkit-font-smoothing: none;`

#### 卡片样式（替换原"白底+黑描边+硬阴影"）

每张卡片做成一个**像素方块**：

- 背景用 8x8 像素重复纹理（CSS 渐变模拟），3 选 1 随机：草方块 / 石头 / 木板
- 4 周边框做出**3D 立体感**：上+左用浅色（亮 +20%），下+右用深色（暗 -20%）—— 这是 Minecraft 块的标志性立体效果
- 卡片角不要 round —— 保持 0px 直角
- 卡片之间用"草地"间隙分隔（一条 8px 高的绿色像素带）

#### 卡片编号

不用圆球，改成 **Minecraft 经验等级** 风格：左上角一个绿色菱形，里面白字"1"~"6"，模拟游戏左下角的等级显示。

#### 每张卡片的主题装饰（替换原 emoji）

| 卡片 | 内容 | Minecraft 装饰 |
|---|---|---|
| 1 | 自我介绍 | 像素 Steve 头像（16x16，CSS 画或 SVG） |
| 2 | 邀请同行 | 像素指南针（旋转动画） |
| 3 | 摩天轮 + up up up | **用方块堆出来的像素摩天轮**（CSS grid 8x8 像素），缓慢旋转 |
| 4 | 一家三口 + Yum | 像素红苹果 + 烤鸡腿（HTML emoji 不要，自己画或用 emoji 但加像素化滤镜 `image-rendering: pixelated; transform: scale(2)`） |
| 5 | 夜晚灯光 | 卡片底色变 `--mc-sky-night`，文字变白色，右上角一个像素月亮，背景洒像素星星（用 `radial-gradient` 多点叠加） |
| 6 | 告别 | 像素红色心形（Minecraft 生命值图标） |

#### "OH Bay" 标题

在最顶部固定栏，做成**3D 像素积木字**：每个字母用 5x7 像素点阵搭建，O 用金色（金块），H 用青色（钻石），Bay 用绿色（绿宝石）。整体可以缓慢上下浮动 2px，像漂浮的方块。

#### 进度条

底部 6 个小圆点 → 改成 **6 颗像素红心**（Minecraft 生命值图标）。已读过的红心是满血红色 `--mc-redstone`，未读的是空心灰 `--mc-stone`。读过 6 句后弹出一个 8-bit 烟花动画 + 像素文字 "Achievement Unlocked: 跟读完成！"。

#### 顶部"全部朗读"按钮

做成一个 Minecraft **绿色按钮**（仿 GUI 按钮样式）：纯色方块 + 立体边 + 内部白字阴影。

#### 语速调节

⚠️ **删除**——音频是真人录的，无法调速（HTML5 audio 的 playbackRate 会变调，对 7 岁孩子听感不好）。如果一定要保留，用 0.85/1.0/1.15 三档按钮（不要滑块），并明确写 "playbackRate=1.0" 是默认值。

---

### 【6 句内容 + 关键词高亮规则】

内容沿用之前的最终适龄版（不变）。彩色高亮规则按 Minecraft 色板重映射：

| 类别 | 词 | 颜色 |
|---|---|---|
| 感叹词 | Hi / Look / Wow / Yum / Bye-bye | `--mc-gold`（金色，像 XP 球） |
| 动作词 | walk / play / eat / come / see / love | `--mc-grass-top`（草绿） |
| 颜色词 Red | Red | `--mc-redstone` |
| 颜色词 yellow | yellow | `--mc-gold` 加背景块 |
| 颜色词 blue | blue | `--mc-diamond`（钻石青，比纯蓝更"游戏感"） |
| `up, up, up` | 阶梯式上移（4px / 8px / 12px），并轻微旋转，像方块被推上去 | `--mc-diamond` |
| `Yum, yum, yum!` | VT323 字体 + 加粗 + 像素抖动动画（每 0.5s 抖一下） | `--mc-gold` |
| `Ferris wheel` | 整词加链接样式（不真链接），点击时这词在卡片上短暂"旋转" | — |

---

### 【交互细节】

1. 单击卡片播放按钮 → 用上面"声音源头"约定的逻辑播放 3 遍
2. 顶部"全部朗读"按钮 → 依次走完 6 张卡片各 1 遍（自动滚动到当前卡片）
3. 底部红心进度用 `localStorage` 记录今日进度（key 用 `oh-bay-progress-YYYY-MM-DD`），过了今天清零
4. 每完成 1 张卡片播放 → 播放一个简短的"叮"音效（可选：用 Minecraft 经验球音效的 base64 嵌入，找不到就用浏览器自带 `new Audio()` 播一段 200ms 的 sine wave）

---

### 【手机端要求】

- 卡片宽度 92vw，最大 480px
- 像素字体 Press Start 2P 在 14px 以上才可读，正文用 16px，副标题 18px，标题 22px
- 长句（卡片 3、4）用 VT323 24px 替代，否则塞不下
- 播放按钮 64x64，做成 Minecraft 按钮样式（▶ 是白色像素三角）
- 整页不出现横向滚动条
- 顶部固定栏背景做成 Minecraft 工具栏（hotbar）样式：深灰底 + 9 格分隔，中间一格放标题"OH Bay"

---

### 【输出】

一个完整的 single-file HTML，所有 CSS 和 JS 内嵌，打开即用。**额外要求**：

- 在 `<head>` 顶部用注释列出所有需要外部资源的依赖（Google Fonts URL、音频文件路径），方便我检查
- 在 JS 的 `SENTENCES` 数组上方用大段注释明确标注 "TODO: 替换为实测时间码"
- 如果你选了"方案 B（6 个 mp3）"，在 HTML 顶部注释列出我需要切片的 6 个目标文件名

---

## 我自己后续要做的事

1. 把 `oh-bay-prompt-minecraft.md` + `audio-data.js` 一起拖给 Claude Design
2. 拿到 HTML 后直接 AirDrop / 微信发到孩子手机，浏览器打开即可（音频已 base64 内嵌，不需要任何外部资源）
3. 视觉如果像素感不够"硬"，让 Claude Design 把所有 `border-radius` 强制改 0、所有图片加 `image-rendering: pixelated`

### 重录某段

如某段录得不满意，重录后转码替换并重新生成 `audio-data.js`：

```bash
ffmpeg -y -i secN.m4a -c:a libmp3lame -b:a 128k audio/0N.mp3
# 然后重跑 base64 打包脚本
```
