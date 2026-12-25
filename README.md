# 基于 CnOCR 的图片文字识别（OCR）基础应用

## 1. 项目简介

本项目为《人工智能概论》实践任务，选题类型为 **AI 应用开发型**。

功能目标：输入一张包含文字的图片（支持汉字、英文、数字及常见符号），自动检测并识别图中的文字，提取为纯文本并保存到 `output.txt` 文件中。

技术路线：使用 Python 调用开源 OCR 库 **CnOCR** 的预训练模型，完成文字检测与文字识别；通过批量脚本对多张不同场景的测试图片进行识别，并对结果进行对比分析。

---

## 2. 运行环境与依赖

- 操作系统：Windows
- Python 版本：Python 3.13
- 核心库：`cnocr`
- 依赖修正：`rapidocr==3.9.2`（解决高版本导入 `resolve_model_key` 报错问题）

安装命令：

```bash
pip install cnocr[ort-cpu] -i https://mirrors.aliyun.com/pypi/simple
pip install rapidocr==3.9.2 -i https://mirrors.aliyun.com/pypi/simple
```
---

## 3. 项目文件结构

ocr-homework/
├── ocr_demo.py      # OCR 批量识别主程序
├── test1.png        # 测试图1：咖啡馆招牌与手写黑板（复杂实景）
├── test2.png        # 测试图2：便签纸会议记录（斜拍手写体）
├── test3.png        # 测试图3：中英双栏印刷文档与表格
├── test4.png        # 测试图4：人工智能主题海报（中英术语）
├── test5.png        # 测试图5：小尺寸高对比度英文单词
├── output.txt       # 程序运行后生成的识别结果
└── README.md        # 项目说明文档

---

## 4. 使用方法

1. 将待识别图片（.png / .jpg / .jpeg）放在与 ocr_demo.py 相同的文件夹中；
2. 在终端进入该文件夹并运行：

```bash
python ocr_demo.py
```

3. 程序会自动扫描当前文件夹中的所有图片，逐张识别并在终端打印结果，同时把所有提取文本写入 output.txt。

核心代码逻辑：
```bash
import os
from cnocr import CnOcr

ocr = CnOcr()
images = [f for f in os.listdir(".") if f.lower().endswith((".png", ".jpg", ".jpeg"))]
images.sort()

all_output = []
for img in images:
    result = ocr.ocr(img)
    texts = [item["text"] for item in result]
    all_output.append(f"===== {img} =====")
    all_output.extend(texts)
    all_output.append("")

with open("output.txt", "w", encoding="utf-8") as f:
    f.write("\\n".join(all_output))
```
## 5. 测试设计与结果分析

为了检验基础 OCR 功能在不同场景下的效果，准备了 5 张不同特点的图片进行测试，结果保存在 output.txt。

—————————————————————————————————————————————————————————————————————————————————————————
| 图片| 场景 | 识别效果 | 典型问题 |
|---|---|---|---|
| test1.png | 咖啡馆实景/黑板 | 大字中英文可识别 | 营业时间误识、手写错字、图标和水印混入 |
| test2.png | 斜拍便签/手写 | 会议要点与邮箱可识别 | 电话漏字、Friday 漏字母、邮箱多空格 |
| test3.png | 双栏印刷文档+表格 | 正文与公式较准确 | 双栏顺序交错、表格变纯文本、F1 误识 |
| test4.png | 海报中英术语 | 大标题与术语基本准确 | Natural 误识、竖线丢失、AI图标变 Al |
| test5.png | 小尺寸英文单词 | 成功识别 Safety | 清晰大字可用，模糊畸变难保证 |
——————————————————————————————————————————————————————————————————————————————————————————

测试结论：
1. 清晰印刷体、大字、中英混排场景下，基础模型识别效果较好；
2. 实拍复杂背景、手写体、艺术字、阴影反光场景下，容易出现漏字、错字；
3. 多栏排版和表格内容虽然能被提取，但版面结构、阅读顺序会丢失；
4. 图标、水印会被误当作正文识别；
5. 相似字符容易混淆，如 AI / Al / A|、1 / l、N / M。

---

## 6. 当前功能的不足

1. 未做图像预处理（倾斜校正、去噪、对比度增强、放大），实拍图性能下降；
2. 未做版面分析，双栏文档阅读顺序混乱，表格无法保留行列结构；
3. 未过滤装饰图案、图标和图片水印；
4. 仅输出文本，未利用置信度做低质量结果提示；
5. 缺少后处理纠错和格式校验（电话、邮箱、专有名词等）。

---

## 7. 改进方向

· 在识别前加入灰度化、去噪、自适应二值化、透视/倾斜矫正；
· 对多栏文档先做分栏检测，再按栏输出；对表格单独做结构识别；
· 增加水印与图标过滤规则；
· 利用识别置信度 score 标记低可信文本，结合正则表达式或词典做后处理纠错；
· 后续可增加简单的图形界面，让用户直接选择图片并查看识别结果。

---

## 8. 运行结果示例（节选）

详见仓库中的 output.txt，例如 test3.png 识别节选：

```text
Machine Learning Overview
机器学习概述
1. 机器学习是人工智能的核心分支。
1. Machine learning is a core branch of artificial intelligence.
...
Accuracy = (TP + TN) / (TP + TN + FP + FN)
Recall = TP / (TP + FN)
F1=2PR/(P+R)
```

---
