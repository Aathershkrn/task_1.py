# AI Task Repository

This repository contains various AI and machine learning tasks including face detection and natural language processing.

## Project Structure

```
├── task01/
│   ├── task_1.py          # NLTK text processing task
│   └── nltk.download('punkt')  # NLTK data download script
├── task_2.py/
│   └── facedetecion.py    # Face detection implementation
├── face.jpg               # Sample image for face detection
├── README.md              # This file
└── .gitignore            # Git ignore rules
```

## Tasks Included

### Task 1: NLTK Text Processing

- Located in `task01/task_1.py`
- Uses NLTK library for natural language processing
- Includes tokenization and text analysis

### Task 2: Face Detection

- Located in `task_2.py/facedetecion.py`
- Implements face detection using computer vision techniques
- Works with the provided `face.jpg` sample image

## Setup Instructions

1. Clone this repository:

   ```bash
   git clone [your-github-url]
   cd [repository-name]
   ```

2. Install required dependencies:

   ```bash
   pip install nltk opencv-python numpy
   ```

3. For NLTK tasks, download required data:
   ```bash
   python task01/nltk.download('punkt')
   ```

## Usage

### Running Task 1 (NLTK):

```bash
python task01/task_1.py
```

### Running Task 2 (Face Detection):

```bash
python task_2.py/facedetecion.py
```

## Contributing

Feel free to submit issues and enhancement requests!
