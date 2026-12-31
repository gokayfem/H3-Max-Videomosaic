import cv2
import numpy as np

from videomosaic.media import contact_sheet, save_rgb


def read_rgb(path):
    encoded = np.frombuffer(path.read_bytes(), np.uint8)
    return cv2.cvtColor(cv2.imdecode(encoded, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)


def test_keyframe_preserves_rgb_on_unicode_paths(tmp_path):
    path = tmp_path / "é" / "first.jpg"
    red = np.full((32, 32, 3), (255, 0, 0), np.uint8)
    save_rgb(path, red, quality=95)
    np.testing.assert_allclose(read_rgb(path), red, atol=3)


def test_contact_sheet_centers_images_and_keeps_captions_in_their_cell(tmp_path):
    path = tmp_path / "sheet.png"
    frame = np.full((100, 200, 3), (0, 0, 255), np.uint8)
    contact_sheet([("sample", frame)], path, columns=2, thumb=(80, 80))
    image = read_rgb(path)
    assert image.shape == (108, 160, 3)
    assert (image[:20] == 20).all()
    assert (image[20:60, :80] == [0, 0, 255]).all()
    assert (image[80:, :80] > 20).any()
    assert (image[:, 80:] == 20).all()
