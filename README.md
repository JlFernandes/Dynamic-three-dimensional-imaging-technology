# 动态三维成像技术

深圳大学 · 光信息科学与技术 · 2016 年本科毕业设计 ｜ [English](README.en.md)

一颗小球落下时，投在球面上的彩色条纹会随之弯曲。相机记录这些变化，程序通过相邻三条颜色识别每条条纹，再利用白板标定数据估计表面高度。下面是当年实验重建出的运动过程。

![小球自由落体的三维曲面回放](modern/motion.gif)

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
