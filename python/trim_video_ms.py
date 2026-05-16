import cv2

def trim_video(input_path, output_path, start_sec, end_sec):
    cap = cv2.VideoCapture(input_path)

    if not cap.isOpened():
        print("Error: Cannot open video")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)

    start_frame = int(start_sec * fps)
    end_frame = int(end_sec * fps)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    # Jump directly to start frame
    cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame)

    current_frame = start_frame

    while current_frame <= end_frame:
        ret, frame = cap.read()
        if not ret:
            break

        out.write(frame)
        current_frame += 1

    cap.release()
    out.release()

    print("Trimmed video saved successfully!")

# Example usage
trim_video(
    "input.mp4",
    "output_trimmed.mp4",
    start_sec=10.250,   # 10 sec + 250 ms
    end_sec=20.750      # 20 sec + 750 ms
)