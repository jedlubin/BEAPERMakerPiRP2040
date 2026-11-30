# Activity B00: Getting Started
Welcome to the Beginner Microcontroller Curriculum for the Cytron Maker Pi RP2040!

This curriculum is designed for absolute beginners- you can begin here without any prior programming or electronics experience.

I have made it with the intent of using it in a classroom setting, but I have tried to make it accessible and intuitive for self study too.

Let's get started!

## How are the lessons and curriculum organized?
Each lesson in this curriculum is designed to teach you how to do something new with your microcontroller. You will start with output, i.e. getting your board to turn on an LED. Then you will learn to time your outputs, i.e. to make the LED blink on and off. You will continute step by step, mastering a new skill in each lesson and adding more and more complexity to your programs.

Each lesson is broken down into three parts:
1) Starter Program
2) Guided Exploration
3) Extension Activities

### Starter Program
Each lesson begins with a short program that demonstrates the basics of the skill you will learn. You should begin by reading the program and trying your best to predict what it will do- your prediction might be wrong and that's ok!

You can then copy the program into your code editor or IDE. The curriculum comes with ready to use Python files (the ones with .py extensions), but it is good practice to type them up yourself- you will discover and get used to fixing all kinds of common errors this way. Once your program is copied into the editor, you can run it... What happens? Was your prediction correct?

### Guided Exploration
From there, there will be a number of activities that guide you through an investigation of how exactly the program works and what each line of code does. Some of these activities will ask you to modify or add to the starter program. By the end of this section you should have a pretty good grasp on the concepts and tools introduced in the lesson.

### Extension Activities
Finally, you will take on more involved challenges with less direct instruction and guidance. Sometimes you will make new programs from scratch. You will have to think creatively about how to deploy the skills you've learned to solve novel and challenging problems- in other words, this is the ~~hard~~ *fun* part!

## What you need
- A computer (almost any computer will do)
- [Cytron Maker Pi RP2040](https://www.cytron.io/p-maker-pi-rp2040-simplifying-robotics-with-raspberry-pi-rp2040): This is the device you will be programming
- An editor or IDE
- A current version of MicroPython
- The ```Maker_Pi.py``` file included with this curriculum

### Computer
The only *must have* feature for your computer is a USB port. A computer running Linux, Windows, or Mac OS is preferred, but it is possible to use a Chromebook or even a mobile device if that is all you have available.

### Maker Pi
The Maker Pi can be purchased online. All of the official vendors are linked on the Cytron website, [https://www.cytron.io](https://www.cytron.io/p-maker-pi-rp2040-simplifying-robotics-with-raspberry-pi-rp2040). Your board may not come with a Micro-USB cable, in which case you will also need to purchase one.

### Editor or IDE
This is the program you will use to write code, send it to your Maker Pi, and run it. Some good options are [Thonny](https://thonny.org), [Visual Studio Code](https://code.visualstudio.com/), and [PyCharm](https://www.jetbrains.com/pycharm/). Thonny is a great choice for absolute beginners, but if you have coded before and/or feel comfortable setting up and using software with a bit of a learning curve, the other programs have features that will come in handy as you become a more mature programmer. If you already have software you like for writing programs ou can probably continue to use it, just make sure it is compatible with MicroPython and RP2040 devices, and install any neccesary plug-ins before continuing.

### MicroPython
The Maker Pi RP2040 is based on the Raspberry Pi Pico, and you can install the version of MicroPython for that board.

Thonny, VS Code, and PyCharm all have built-in features to install MicroPython on a connected board, but you can also download and install MicroPython using the downloads and instructions on the [MicroPython webpage](https://micropython.org/download/RPI_PICO/).

### Maker_Pi.py
Finally, you will need to copy the Maker_Pi module to your Maker Pi board. Any compatible editor should have a way to save/copy/upload python files into the board's storage; you can find instructions in your chosen program's documentation.

## Acknowledgements

This curriculum is based on an excellent curriculum from [mirobo](https://mirobo.tech) for their Beginner Electronics And Programming Educational Robot, or BEAPER. The original curriculum can be found here: [https://github.com/mirobotech/BEAPER-Pico](https://github.com/mirobotech/BEAPER-Pico)

I also owe much to the Raspberry Pi foundation and Dr. Sue Sentance for their work developing the PRIMM framework for computer science education. Their work is the foundation on which my teaching practice and this curriculum stand.