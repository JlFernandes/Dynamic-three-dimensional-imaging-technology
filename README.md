# 动态三维成像技术

深圳大学 · 光信息科学与技术 · 2016 年本科毕业设计 ｜ [English](README.en.md)

一颗小球落下时，投在球面上的彩色条纹会随之弯曲。相机记录这些变化，程序通过相邻三条颜色识别每条条纹，再利用白板标定数据估计表面高度。

## 成像原理\n\n![投影仪打出彩色条纹，相机记录条纹弯曲，程序重建小球表面](modern/principle.gif)\n\n原理示意（模拟动画）。观察中间画面里的条纹，小球经过时它会弯曲，离开后又变直。程序根据条纹相对白板参考位置的偏移量，结合标定数据算出表面高度。\n\n## 实验回放

| 2016 · 毕设原始曲面 | 2026-12-18 · 俯视图重新绘制 |
|---|---|
| ![原始实验](modern/motion.gif) | ![相对亮度曲面](modern/relative.gif) |

左侧回放当年的 MATLAB 曲面。右侧把同编号俯视图的亮度画成起伏，纵向没有毫米刻度。两边都使用历史实验结果。

**新版算法实测** ｜ 另外从 13 张白板原始照片重新解码，留出 8 个高度验证，平均绝对高度误差 **0.349 mm**。[查看逐组结果和算法说明](modern/results.md)

**[下载离线查看器](https://github.com/JlFernandes/Dynamic-three-dimensional-imaging-technology/raw/refs/heads/master/modern/viewer.html)** · [实验与源码导读](modern/guide.md) · [2018 年上传的原版](https://github.com/JlFernandes/Dynamic-three-dimensional-imaging-technology/tree/c5a1de5fbd53c4c031b6cb1f9f098c6897ffabf5)

保存 viewer.html 后用浏览器打开。切换到「玩具点云」可以拖动旋转、缩放查看 531 个测量点。点云和小球来自两次独立实验。

## 从实验到回放

论文记录了 500 帧/秒的高速拍摄，随后离线处理。上图使用原有的 90 张 MATLAB 曲面图重新合成，按帧编号和论文采集速度折算约为四倍慢放。相机原始高速序列和完整批处理程序尚未在仓库中找到。

## 在本地复现展示

下载整个仓库并解压，在根目录运行以下命令。已用 Python 3.12 测试。

```sh
python -m pip install numpy scipy pillow
python modern/replay.py
```

脚本检查编码表、复算一个标定样例，随后生成 modern/motion.gif 和 modern/viewer.html。原始 MATLAB 文件、数据与图片保留在 CODE、data 和 image 中。
