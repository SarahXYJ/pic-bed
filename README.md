# pic-bed

基于 GitHub Pages 的个人图片与 MP3 文件托管。

## 上传 MP3

打开 [audio 目录](https://github.com/SarahXYJ/pic-bed/tree/main/audio)，点击 Add file → Upload files，上传并提交 MP3，等待 Pages 部署完成。

例如 audio/song.mp3 对应 https://SarahXYJ.github.io/pic-bed/audio/song.mp3 。示例文件尚未上传。网页上传单文件上限为 25 MiB。

## 图片压缩

仓库目前只有测试 SVG。大图片加载慢时，先压缩再上传；网页设置宽高不能减少文件下载量。

安装 Python 与 Pillow 后，在仓库目录运行：

```sh
python -m pip install Pillow
python tools/optimize_images.py images optimized --max-size 1600 --quality 82
```

工具处理 JPEG、PNG、静态 WebP，跳过动画；保留透明度与正确朝向。保留原图和旧链接，不覆盖已有副本。只保存体积更小的 WebP，默认最长边 1600 像素、质量 82（有损压缩）。元数据不写入副本。请检查观感后上传 optimized 目录，改用新链接。例如 images/photo.jpg 生成 optimized/photo.jpg.webp。

访问地址：https://SarahXYJ.github.io/pic-bed/optimized/photo.jpg.webp

这是上传前工具，尚未设置自动后台压缩。网络线路造成的延迟不能仅靠压缩彻底消除。

## 原图片目录与 PicGo

images/ 通用图片；product/ 项目图片；blog/ 博客图片；temp/ 临时图片。

```text
Repo: SarahXYJ/pic-bed
Branch: main
Path: images/
Custom URL: https://SarahXYJ.github.io/pic-bed
```

测试图片：https://SarahXYJ.github.io/pic-bed/images/test.svg

Token 使用仅授权本仓库的 Contents 读写权限，不要提交到仓库。
