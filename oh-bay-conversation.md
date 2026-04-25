# OH Bay 儿童英文跟读项目 — 对话记录

> 用于：把孩子(7岁,Grade 1)在 OH Bay 录制英文背诵视频 + 制作跟读练习材料
> 已完成：英文稿适龄优化、A4 单页打印版 HTML
> 待完成：Claude Design 跟读动画页面

---

## 一、需求起点

**用户需求**：给 7 岁孩子录制视频，让他在 OH Bay 景点背诵英文。GPT 给的原稿太机械，没有英文原声意境。希望优化或重写，既容易记忆，又有原生英文感觉。同时希望做成动画跟读视频，降低家长带读成本。

**GPT 原稿**：

```
Hello everyone.
My name is Mu Yushu.
I am in Class 4, Grade 1.
I am from Xin'an Waiguoyu Zhongxue Primary School Department.

Today I want to talk about OH Bay.

OH Bay is in Shenzhen.
It is near the sea.
It is big and beautiful.

There is a big Ferris wheel.
It is very high.
It is very beautiful.

I go to OH Bay with my family.
We can walk there.
We can play there.
We can eat nice food there.

At night, the lights are beautiful.
On the weekend, many families go there.

I like OH Bay.
It is fun.
I am happy there.

Thank you!
```

---

## 二、原稿问题诊断

GPT 稿子是**中式英语作文思维**——每句都是主谓宾平铺陈述，像填空。真正英语母语儿童表达有三个特征原稿完全没做到：

1. **有节奏感**（重音+押韵+停顿）——孩子容易背，听起来也自然
2. **有画面和感官**（能看到、听到、闻到什么）——而不是 "It is big. It is beautiful."
3. **有"小孩的声音"**（惊叹、感受、小互动）——而不是报告腔

---

## 三、第一版重写（约 110 词，押韵版）

```
Hi everyone! I'm Mu Yushu.
I'm in Grade 1, Class 4,
from Xin'an Foreign Language School.

Today, come with me to OH Bay!

OH Bay is by the sea, in Shenzhen city.
The wind is fresh, the waves say "hi"!

Look up — a giant Ferris wheel!
Round and round, up to the sky.
So big, so bright — wow, so high!

I come here with Mom and Dad.
We walk, we play, we laugh, we eat.
Yummy food — oh, what a treat!

When the sun goes down, the lights come on.
The whole bay shines like a starry night.

I love OH Bay. It makes me smile.
Come and see it — it's worth your while!

Thank you!
```

**设计逻辑**：
- 押韵锚点：sky/high、eat/treat、night/bright、smile/while
- 三拍节奏句："We walk, we play, we laugh, we eat."、"So big, so bright, so high!"
- 感官动词替代 be 动词：look、come、shines、makes me smile

---

## 四、适龄性二次评估（用户提示孩子 7 岁）

**长度问题**：110 词对 7 岁(Grade 1)偏长。一年级日常课堂词汇量 200-400 词，视频背诵 60-80 词比较舒服。

**难词排查**（7 岁可能卡住）：
- `giant` — 不如 `big` 熟
- `fresh`(形容风) — 抽象
- `treat`(名词,"享受") — 超纲
- `starry` — 超纲，且和 night 连读有难度
- `worth your while` — **成人习语，7 岁完全不该用**
- `shines` — 三单 s 对一年级发音是小坎

**句式问题**：
- "When the sun goes down, the lights come on." — 两个从句叠加，偏长
- "It makes me smile." — 使役结构，一年级没学到

---

## 五、最终适龄版本（约 70 词）✅

```
Hi! I'm Mu Yushu.
I'm in Class 4, Grade 1.

Today, come to OH Bay with me!

OH Bay is in Shenzhen, by the sea.
Look! A big Ferris wheel!
It goes up, up, up — so high!

I come here with Mom and Dad.
We walk. We play. We eat good food.
Yum, yum, yum!

At night, the lights go on.
Red, yellow, blue — so pretty!

I love OH Bay!
Come and see. Bye-bye!
```

**设计逻辑**：

1. **词全部在一年级射程内**：big / high / good / pretty / love / come / see / walk / play / eat
2. **拟声和重复代替难词**：
   - `up, up, up` 替代 `giant`
   - `Yum, yum, yum` 替代 `treat`
   - `Red, yellow, blue` 替代 `starry/shines`（颜色是一年级最扎实的词）
3. **短句为主，最长 7 词**："I come here with Mom and Dad."
4. **保留英文原生感锚点**：Hi! / Wow / Yum / Bye-bye 等感叹词

**学校名处理**：
- 原稿 "Xin'an Waiguoyu Zhongxue Primary School Department" 拼音+英文混读太长
- 推荐方案：删掉，只保留班级
- 备选：简化为 "I'm from Xin'an Primary School."

**录制小贴士**：
- 重点不是"读准"，而是表演
- 遇到 wow/oh/hi 时表情放大
- 押韵词稍微拖长
- "Look up —" 时真的抬头看摩天轮
- 最后 "Come and see it!" 对着镜头挥手

---

## 六、A4 打印版设计要点

**视觉记忆锚点**：
- "OH Bay" 三字母分别用黄/青/红——和后面 "Red, yellow, blue" 颜色词呼应
- `up, up, up` 用阶梯式上升排版，提示读出上扬感
- `Yum, yum, yum` 手写体 + 黄色，提示要"演"出来
- `Red / yellow / blue` 真的用对应颜色显示

**6 张卡片分段**：对应 6 个朗读停顿，编号圆球黄蓝交替

**底部 5 颗星**：每完整朗读一次涂一颗，集满奖励（一年级老师常用激励法）

**配色变量**：
```css
--ink: #2b2118;      /* 主文字 */
--paper: #fffaf0;    /* 米色底 */
--sun: #ffb800;      /* 黄 */
--sea: #2ec4d6;      /* 青 */
--coral: #ff6b6b;    /* 珊瑚红 */
--leaf: #4caf50;     /* 草绿 */
--sky: #5b8def;      /* 天蓝 */
```

**字体**：Fredoka(主) + Caveat(手写)

**最终版尺寸（v3，单页 A4）**：
| 元素 | 尺寸 |
|---|---|
| 标题 | 38pt |
| 正文 | 16pt |
| 副标题 | 20pt / 16pt |
| 卡片间距 | 4mm |
| 卡片内边距 | 5mm/6mm |
| 页边距 | 14mm/16mm |
| 编号圆球 | 11mm |
| 星星 | 11mm |

打印需勾选**「背景图形」**（Chrome 里叫 Background graphics），否则颜色块会丢。

---

## 七、Claude Design 跟读动画 Prompt（已确认）

```
帮我做一个手机端的英文跟读练习页面，给 7 岁孩子用。
打开就能用，不需要登录，纯前端 HTML 单文件。

【核心功能】
1. 6 句英文逐句显示，每句一张大卡片，垂直排列，可滑动浏览
2. 每张卡片有一个大的圆形「播放」按钮（▶️）
3. 点击播放按钮 → 用浏览器自带的 Web Speech API（speechSynthesis）朗读这句
4. 默认朗读 3 遍，每遍之间停顿 1 秒（让孩子跟读）
5. 朗读时当前卡片高亮放大、其他卡片变灰
6. 朗读到哪个词，那个词就变红加粗（用 SpeechSynthesisUtterance 的 onboundary 事件实现单词高亮）
7. 朗读语言用 en-US，语速 rate=0.8（稍慢，方便跟读）
8. 选择儿童友好的英文女声（优先匹配 voice 名字含 "kid"/"child"/"female"/"Samantha"/"Karen" 的）

【6 句内容】（每句一张卡片）
卡片 1：Hi! I'm Mu Yushu. I'm in Class 4, Grade 1.
卡片 2：Today, come to OH Bay with me!
卡片 3：OH Bay is in Shenzhen, by the sea. Look! A big Ferris wheel! It goes up, up, up — so high!
卡片 4：I come here with Mom and Dad. We walk. We play. We eat good food. Yum, yum, yum!
卡片 5：At night, the lights go on. Red, yellow, blue — so pretty!
卡片 6：I love OH Bay! Come and see. Bye-bye!

【重点词预先彩色高亮】（不依赖朗读，是 CSS 静态颜色）
- 感叹词：Hi / Look / Wow / Yum / Bye-bye → 珊瑚红 #ff6b6b 加粗
- 动作词：walk / play / eat / come / see / love → 草绿 #4caf50 加粗
- 颜色词必须显示对应真实颜色：
  Red → 红色 #ff6b6b
  yellow → 黄色背景块 #ffb800
  blue → 蓝色 #5b8def
- "up, up, up" → 阶梯式排版（第一个 up 正常位置，第二个 up 上移 4px，第三个 up 上移 8px），珊瑚红
- "Yum, yum, yum!" → 手写字体（Caveat），橙黄色 #ffb800，大一号

【视觉风格】
- 暖米色底（#fffaf0），不要纯白
- 卡片白底，2.5px 黑色描边，圆角 16px，右下方有 4px 黑色硬阴影（孟菲斯/绘本风）
- 主字体：Fredoka（圆润），副字体：Caveat（手写）
- 卡片编号 1-6 用圆球标在左上角，黄色和蓝色交替
- 每张卡片配一个对应表情符号装饰（👋 🚶 🎡 👨‍👩‍👦 ✨ ❤️）

【交互细节】
- 单击播放按钮 → 朗读 3 遍
- 朗读期间播放按钮变成「⏸️」，再次点击可中断
- 朗读完成自动恢复
- 顶部有一个「全部朗读」大按钮，依次播放 6 张卡片各 1 遍
- 顶部有语速调节滑块（0.6 - 1.0，默认 0.8）
- 底部有 6 个小圆点，对应 6 句，已经朗读过的变成实心黄色（本地 localStorage 记录今日进度）

【手机端要求】
- 卡片宽度 90vw，字号至少 22px（一年级孩子要看得清）
- 播放按钮直径 60px，方便手指点
- 整页不出现横向滚动条
- 顶部固定标题栏「OH Bay 🎡 跟我读」

输出一个完整的 single-file HTML，所有 CSS 和 JS 内嵌，打开即用。
```

---

## 八、Web Speech API 注意事项

**关于"押韵词变色"**：原文短稿没有押韵词，已替换为**功能性高亮**（感叹/动作/颜色三类）。如果想要押韵效果，需要回到 110 词长版（sky/high、eat/treat、night/bright），但词汇对 7 岁偏难。

**API 真实表现**：
- iOS Safari 和安卓 Chrome 都原生支持 `speechSynthesis`，无需 SDK
- **儿童音色不保证有**——iOS 一般有 Samantha、Karen 等女声成人，安卓看厂商。脚本写了优先匹配，匹配不到用默认英文女声
- **如对发音质量要求高**：可加降级方案，让用户预录 mp3

**大概率要微调的两点**：
1. 单词级高亮（onboundary）在部分安卓浏览器不触发 word 级回调，只触发 sentence 级——降级处理：「如果 onboundary 不返回 word，就退化为整句变红」
2. 第一次点击播放可能因 voices 列表未加载完没声音——加 `speechSynthesis.onvoiceschanged` 处理

---

## 九、文件产出清单

- `oh-bay-reading.html`（v1，第一版打印版，溢出）
- `oh-bay-reading-compact.html`（v2，过度压缩版，字号偏小）
- `oh-bay-reading-v3.html`（v3，**最终版**，单页 A4 刚好）

---

## 十、后续在 Claude CLI 继续的事项

可能要做的下一步：

1. 把 Claude Design Prompt 在 Claude CLI 里跑一版，看输出质量
2. 单元测试 Web Speech API 在常用机型（iPhone/华为/小米）的可用性
3. 如果 Web Speech 效果不稳定，准备降级方案：录一段家长/老师朗读 mp3
4. 视频录制的拍摄分镜规划（如需要）
5. 后续还可以做配套的：单词卡（flashcard）、家长跟读评分表
