import cv2

def trim_video(input_path, output_path, start_sec, end_sec):
    cap = cv2.VideoCapture(input_path)

    if not cap.isOpened():
        print("Error: Cannot open video")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    start_frame = int(start_sec * fps)
    end_frame = int(end_sec * fps)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    current_frame = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if start_frame <= current_frame <= end_frame:
            out.write(frame)

        if current_frame > end_frame:
            break

        current_frame += 1

    cap.release()
    out.release()
    print("Trimmed video saved successfully!")

# Example usage
trim_video("input.mp4", "output_trimmed.mp4", start_sec=10, end_sec=20)