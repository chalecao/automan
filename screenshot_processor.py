#!/usr/bin/env python3
"""
Screenshot processor to convert screenshots to action point marked images
"""

import pytesseract
import matplotlib.pyplot as plt
import io
import base64
from PIL import Image

class ScreenshotProcessor:
    def __init__(self):
        pass
    
    def merge_boxes(self, boxes, x_threshold=20, y_threshold=10):
        """Merge overlapping or adjacent text boxes"""
        if not boxes:
            return []

        merged = []
        current_box = boxes[0]

        for next_box in boxes[1:]:
            c_xmin, c_ymin, c_xmax, c_ymax = current_box
            n_xmin, n_ymin, n_xmax, n_ymax = next_box

            # Check if boxes intersect
            x_overlap = max(c_xmin, n_xmin) < min(c_xmax, n_xmax)
            y_overlap = max(c_ymin, n_ymin) < min(c_ymax, n_ymax)
            is_intersecting = x_overlap and y_overlap

            # Check if boxes are aligned and close
            vertical_aligned = abs(c_ymin - n_ymin) < y_threshold and abs(c_ymax - n_ymax) < y_threshold
            horizontal_dist = n_xmin - c_xmax
            is_close = vertical_aligned and (horizontal_dist < x_threshold and horizontal_dist >= 0)

            if is_intersecting or is_close:
                # Merge boxes
                new_xmin = min(c_xmin, n_xmin)
                new_ymin = min(c_ymin, n_ymin)
                new_xmax = max(c_xmax, n_xmax)
                new_ymax = max(c_ymax, n_ymax)
                current_box = [new_xmin, new_ymin, new_xmax, new_ymax]
            else:
                merged.append(current_box)
                current_box = next_box

        merged.append(current_box)
        return merged
    
    def process_screenshot(self, screenshot_path: str) -> tuple:
        """Process screenshot to create action point marked image"""
        raw_image = Image.open(screenshot_path).convert("RGB")
        
        # Step 1: OCR text detection
        ocr_result = pytesseract.image_to_data(raw_image, output_type=pytesseract.Output.DICT)
        
        text_boxes = []
        for i in range(len(ocr_result["text"])):
            if ocr_result["text"][i].strip():
                x = ocr_result["left"][i]
                y = ocr_result["top"][i]
                w = ocr_result["width"][i]
                h = ocr_result["height"][i]
                text_boxes.append([x, y, x + w, y + h])
        
        # Merge boxes
        text_boxes = self.merge_boxes(text_boxes)
        
        # Step 2: Create marked image
        plt.figure(figsize=(15, 10))
        plt.imshow(raw_image)
        
        # Draw boxes and labels
        for i, (xmin, ymin, xmax, ymax) in enumerate(text_boxes):
            rect = plt.Rectangle((xmin, ymin), xmax - xmin, ymax - ymin, 
                               linewidth=1, edgecolor='red', facecolor='none')
            plt.gca().add_patch(rect)
            
            # Add label
            plt.text(xmin, ymin - 5, f"{i+1}", color='white', fontsize=10, 
                    bbox=dict(facecolor='red', alpha=0.7, edgecolor='none', pad=1))
        
        plt.axis('off')
        plt.tight_layout()
        
        # Save to buffer
        buffer = io.BytesIO()
        plt.savefig(buffer, format='PNG', bbox_inches='tight', pad_inches=0)
        buffer.seek(0)
        
        # Convert to base64
        img_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
        plt.close()
        
        return img_base64, text_boxes
    
    def get_marked_image_base64(self, screenshot_base64: str) -> tuple:
        """Process base64 screenshot to marked image"""
        # Decode base64
        img_data = base64.b64decode(screenshot_base64.split(',')[1])
        temp_path = "/tmp/temp_screenshot.png"
        
        with open(temp_path, 'wb') as f:
            f.write(img_data)
        
        return self.process_screenshot(temp_path, window_only=True)