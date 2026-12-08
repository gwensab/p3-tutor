# Computer Vision Resources

## Knowledge

- [Wikipedia: Foreground detection](https://en.wikipedia.org/wiki/Foreground_detection)
  Frame differencing, mean/median background, running Gaussian, mixture of Gaussians. Use for: the formulas behind motion detection. Some of its notation is inconsistent.
- [OpenCV: How to Use Background Subtraction Methods](https://docs.opencv.org/4.x/d1/dc5/tutorial_background_subtraction.html)
  Official MOG2/KNN tutorial with Python code (seen in search; refuses automated fetches). Use for: running a real subtractor.
- [DebuggerCafe: Moving Object Detection using Frame Differencing](https://debuggercafe.com/moving-object-detection-using-frame-differencing-with-opencv/)
  Median background, absdiff, threshold, dilate, contours, and limits. Use for: a full pipeline.
- [GeeksforGeeks: Background subtraction with a running average](https://www.geeksforgeeks.org/?p=241679)
  `accumulateWeighted` and the role of alpha. Use for: adaptive backgrounds.

## Wisdom (Communities)

- [OpenCV forum](https://forum.opencv.org/about)
  The project's Q&A community. Use for: debugging real motion masks.
