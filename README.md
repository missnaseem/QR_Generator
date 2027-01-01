# QR_Generator

# QR Code Generator Using Python

## Project Overview

A lightweight Python-based QR Code Generator that converts user-provided URLs into QR code images. The application allows users to enter a URL, specify a filename, and generate a QR code in PNG format.

## Features

- Converts URLs into QR codes.
- Accepts dynamic user input.
- Supports custom output filenames.
- Automatically adds the `.png` extension when required.
- Saves generated QR codes locally.
- Simple command-line interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| qrcode | QR code generation |
| Pillow | Image processing |
| VS Code | Development environment |
| Git & GitHub | Version control |

## Installation

Clone the repository:

```bash
git clone https://github.com/missnaseem/QR_Generator.git
```

Navigate to the project directory:

```bash
cd QR_Generator
```

Install the required library:

```bash
pip install "qrcode[pil]"
```

## How to Run

Execute the Python script:

```bash
python main.py
```

Enter the required details:

```text
Enter the URL to generate QR code: https://www.google.com
Enter the filename to save the QR code: google_qr
```

The generated QR code will be saved as `google_qr.png`.

## Project Workflow

1. Accept the URL from the user.
2. Accept the desired output filename.
3. Check and validate the file extension.
4. Generate the QR code using the qrcode library.
5. Save the generated image locally.

## Practical Applications

- Digital business cards
- Website and portfolio sharing
- Product information
- Educational resources
- Digital menus
- Marketing campaigns
- Customer feedback forms

## Learning Outcomes

- Python library integration
- User input handling
- Conditional statements
- String manipulation
- Image generation and file handling
- Git and GitHub version control

## Future Enhancements

- Custom QR code colors and sizes
- URL validation
- Bulk QR code generation
- Graphical user interface
- Business logo integration

## Author

**Saboora Naseem**

Computer Science Student | Business Analyst to be....

GitHub: [missnaseem](https://github.com/missnaseem)
