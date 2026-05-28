# Screenshot Tool

A simple desktop application for taking screenshots with a GUI interface.

## Features

- Clean and simple user interface built with Tkinter
- One-click screenshot capture with a 2-second delay
- Automatic timestamped filenames
- Shows the saved file location after each capture

## Requirements

- Python 3.x
- tkinter (usually comes with Python)
- Pillow (PIL)

## Installation

1. Clone this repository:
```
git clone https://github.com/yourusername/screenshot-tool.git
```

2. Install dependencies:
```
pip install Pillow
```

## Usage

1. Run the application:
```
python screenshot_tool.py
```

2. Click the "Take Screenshot" button
3. Wait 2 seconds for the screenshot to be captured
4. The image will be saved with a timestamp and the location will be displayed

## Configuration

Edit the `SAVE_FOLDER` variable in `screenshot_tool.py` to change where screenshots are saved:

```python
SAVE_FOLDER = r"path\to\your\folder"
```

## License

MIT
