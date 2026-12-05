# OpenCV and Python exercises

A collection of small desktop programs for image processing, camera capture, face and eye detection, template matching and lane detection. Sample images, videos and Haar cascades are bundled in the repository.

## Start with a bundled image

Run in a Python virtual environment from the repository root so relative asset paths resolve:

```sh
python -m pip install -r requirements.txt
python "road lane detection.py"
python "face and eye detection on image.py"
python "template matching.py"
```

The examples open desktop windows. For the Matplotlib lane image on a headless runner, set `MPLBACKEND=Agg`. Video examples use a bundled file or camera index 0. Most video windows close with Q. Exit behavior for individual trackbar exercises is specified in the script.

The optional speech-assistant exercises require a microphone, a working audio backend, PyAudio, SpeechRecognition, pyttsx3 and wikipedia. The Jane scripts use Windows desktop integration. Configure SMTP_USERNAME and SMTP_PASSWORD in the environment only if you intend to use their email feature.

The data exercises also run on a headless machine. Run `python table.py` for the bundled JSON table or `python module.py products.json` for a JSON array of product objects.

To test recording without a webcam or display, run `python "record video bw.py" --source road.mp4 --output road-gray.avi --headless`. Use `record vedio.py` for colour output. The recorders derive frame dimensions from the input.
