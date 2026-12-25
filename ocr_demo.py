import os
from cnocr import CnOcr

ocr = CnOcr()

images = [f for f in os.listdir(".") if f.lower().endswith((".png", ".jpg", ".jpeg"))]
images.sort()

all_output = []

for img in images:
    print(f"\\n===== 正在识别: {img} =====")
    try:
        result = ocr.ocr(img)
        texts = [item["text"] for item in result]

        if not texts:
            print("（未识别到文字）")
            continue

        for t in texts:
            print(t)

        all_output.append(f"===== {img} =====")
        all_output.extend(texts)
        all_output.append("")

    except Exception as e:
        print(f"识别 {img} 出错: {e}")

with open("output.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(all_output))

print("\n全部完成！结果已保存到 output.txt")