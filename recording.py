"""Record a camera or an existing video in colour or grayscale."""
import argparse
from pathlib import Path

import cv2


def record(grayscale=False):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="0", help="Camera index or video file")
    parser.add_argument("--output", type=Path, default=Path("output.avi"))
    parser.add_argument("--headless", action="store_true", help="Skip the preview window")
    args = parser.parse_args()
    source = int(args.source) if args.source.isdecimal() else args.source
    if isinstance(source, str) and Path(source).resolve() == args.output.resolve():
        parser.error("Choose an output file different from the input")
    cap = cv2.VideoCapture(source)
    writer = None
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                if writer is None:
                    parser.exit(1, "Could not read a frame from the selected source\n")
                break
            if writer is None:
                height, width = frame.shape[:2]
                fps = cap.get(cv2.CAP_PROP_FPS)
                writer = cv2.VideoWriter(str(args.output), cv2.VideoWriter_fourcc(*"XVID"),
                                         fps if fps > 0 else 20, (width, height), not grayscale)
                if not writer.isOpened():
                    parser.exit(1, "Could not open the video output\n")
            if grayscale:
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            writer.write(frame)
            if not args.headless:
                cv2.imshow("frame", frame)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break
    finally:
        cap.release()
        if writer is not None:
            writer.release()
        if not args.headless:
            cv2.destroyAllWindows()
