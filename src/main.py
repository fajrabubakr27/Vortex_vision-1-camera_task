import cv2
import os
import time


os.makedirs(r'C:\Users\fajra\PycharmProjects\Task1\assets\output_results', exist_ok=True)


def main():
    cap = cv2.VideoCapture(0)


    mode = 'normal'
    is_recording = False
    video_writer = None

    print("Controls: Q: Quit, R: Rotate, C: Capture, S: Save Video, G: Gray, H: HSV, X: Show All, Z: Normal")

    while True:
        ret, frame = cap.read()
        if not ret:
            break


        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        rotated_frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)


        gray_3ch = cv2.cvtColor(gray_frame, cv2.COLOR_GRAY2BGR)


        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break
        elif key == ord('r'):
            mode = 'rotated'
        elif key == ord('g'):
            mode = 'gray'
        elif key == ord('h'):
            mode = 'hsv'
        elif key == ord('z'):
            mode = 'normal'
        elif key == ord('x'):
            mode = 'multi'
        elif key == ord('c'):
            img_name = rf"C:\Users\fajra\PycharmProjects\Task1\assets\output_results\capture_{int(time.time())}.jpg"
            cv2.imwrite(img_name, frame)
            print(f"Saved: {img_name}")
        elif key == ord('s'):
            if not is_recording:
                fourcc = cv2.VideoWriter_fourcc(*'XVID')
                vid_name = rf"C:\Users\fajra\PycharmProjects\Task1\assets\output_results\video_{int(time.time())}.avi"
                video_writer = cv2.VideoWriter(vid_name, fourcc, 20.0, (frame.shape[1], frame.shape[0]))
                is_recording = True
                print("Started Recording...")
            else:
                is_recording = False
                video_writer.release()
                print("Stopped Recording and Saved.")


        if mode == 'normal':
            display_frame = frame
        elif mode == 'gray':
            display_frame = gray_frame
        elif mode == 'hsv':
            display_frame = hsv_frame
        elif mode == 'rotated':
            display_frame = rotated_frame
        elif mode == 'multi':


            h, w = frame.shape[:2]
            res_rotated = cv2.resize(rotated_frame, (w, h))

            top_row = cv2.hconcat([frame, gray_3ch])
            bottom_row = cv2.hconcat([hsv_frame, res_rotated])
            display_frame = cv2.vconcat([top_row, bottom_row])

            display_frame = cv2.resize(display_frame, (w, h))


        if is_recording and video_writer is not None:

            video_writer.write(frame)
            cv2.putText(display_frame, "REC", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow('Vortex Vision - Task 1', display_frame)

    cap.release()
    if video_writer:
        video_writer.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()