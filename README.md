# MyCalculator

A simple calculator app built with Kivy for Android.

## Features

- Basic arithmetic operations: addition, subtraction, multiplication, division
- Clean and responsive UI
- Designed for touch devices

## Requirements

- Python 3.x
- [Kivy](https://kivy.org/)
- [Buildozer](https://github.com/kivy/buildozer) (for Android packaging)

## Running Locally

1. Install dependencies:
    ```sh
    pip install kivy
    ```

2. Run the app:
    ```sh
    python main.py
    ```

## Building for Android

1. Install Buildozer:
    ```sh
    pip install buildozer
    ```

2. Build the APK:
    ```sh
    buildozer -v android debug
    ```

3. The APK will be in the `bin/` directory.

## License

MIT License