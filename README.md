# Heart Animation

This project generates an animated heart using Python and Matplotlib. The animation draws the heart outline, fills it with color, displays a greeting message, and adds a pulsing effect.

## Mathematical Formulation

The heart shape is generated using the following parametric equations:

$$
x = 16 \sin^3(t)
$$

$$
y = 13 \cos(t) - 5 \cos(2t) - 2 \cos(3t) - \cos(4t)
$$

where $t$ ranges from $0$ to $2\pi$.

## Requirements

- Python 3.x
- numpy
- matplotlib

## Usage

To run the animation and save it as a GIF:

```bash
python heart_animation.py
```

The output will be saved as `valentine_v2.gif` in the same directory.
