class rectangle:
    def __init__(self, left, top, right, bottom):
        self._left = left
        self._top = top
        self._right = right
        self._bottom = bottom

    def left(self): return self._left
    def top(self): return self._top
    def right(self): return self._right
    def bottom(self): return self._bottom

class full_object_detection:
    def __init__(self, parts):
        self.parts = parts
    
    def part(self, i):
        return self.parts[i]
    
    def num_parts(self):
        return len(self.parts)

class point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

def get_frontal_face_detector():
    def detector(gray, upsample_num_times=1):
        # Return a dummy face
        h, w = gray.shape
        return [rectangle(w//4, h//4, 3*w//4, 3*h//4)]
    return detector

def shape_predictor(path):
    def predictor(gray, rect):
        # Return dummy landmarks (68 points)
        parts = [point(0, 0) for _ in range(68)]
        return full_object_detection(parts)
    return predictor
