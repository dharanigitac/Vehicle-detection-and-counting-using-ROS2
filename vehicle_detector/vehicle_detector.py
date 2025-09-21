import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np
from ultralytics import YOLO

class VehicleDetectorNode(Node):
    def __init__(self):
        super().__init__('vehicle_detector_node')
        
        self.line_y = 500  # <--- Adjust this value based on your video resolution
        self.counted_ids = set()
        self.overall_count = 0
        
        
        self.image_publisher = self.create_publisher(Image, 'video_stream', 10)
        self.count_publisher = self.create_publisher(Int32, 'vehicle_count', 10)
        
        
        self.bridge = CvBridge()
        
        
        self.model = YOLO('yolov8n.pt') 
        
        
        self.video_path = '/home/dharani/Downloads/highways.mp4'  # <--- UPDATE THIS PATH
        self.cap = cv2.VideoCapture(self.video_path)
        
        if not self.cap.isOpened():
            self.get_logger().error("Error opening video file")
            self.cap.release()
            
        self.timer = self.create_timer(1.0 / 30.0, self.timer_callback)

    def timer_callback(self):
        self.get_logger().info("Executing timer_callback...")
        ret, frame = self.cap.read()

        if not ret:
            self.get_logger().info("End of video stream. Restarting...")
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            return

        
        results = self.model.track(frame, persist=True)

       
        cv2.line(frame, (0, self.line_y), (frame.shape[1], self.line_y), (0, 255, 255), 2)
        
       
        if results and results[0].boxes.id is not None:
            for box in results[0].boxes:
                
                if int(box.cls[0]) == 2 or int(box.cls[0]) == 7:
                    track_id = int(box.id)
                    x1, y1, x2, y2 = box.xyxy[0]
                    
                    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                    track_id = int(box.id)

                    
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    
                    cv2.putText(frame, f'ID: {track_id}', (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
                    
                    
                    box_center_y = int((y1 + y2) / 2)
                    
                    
                    if box_center_y > self.line_y and track_id not in self.counted_ids:
                        self.overall_count += 1
                        self.counted_ids.add(track_id)
        
       
        cv2.putText(frame, f'Vehicles Passed: {self.overall_count}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        
        
        image_msg = self.bridge.cv2_to_imgmsg(frame, "bgr8")
        self.image_publisher.publish(image_msg)
        
        
        count_msg = Int32()
        count_msg.data = self.overall_count
        self.count_publisher.publish(count_msg)
    
    
    def destroy_node(self):
        self.cap.release()
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    vehicle_detector_node = VehicleDetectorNode()
    rclpy.spin(vehicle_detector_node)
    vehicle_detector_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
