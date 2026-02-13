import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Configuration
HEART_COLOR = "#FF99AC"
BACKGROUND_COLOR = "#FFF0F5"
TEXT_COLOR = "#D14D72"
MESSAGE = "Happy Valentine's Day!"
TO_MSG = "To: My Love"
FROM_MSG = "From: Val"

def heart_function(t):
    """
    Parametric equations for a heart shape.
    x = 16 * sin(t)^3
    y = 13 * cos(t) - 5 * cos(2t) - 2 * cos(3t) - cos(4t)
    """
    x = 16 * np.sin(t) ** 3
    y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)
    return x, y

def create_animation():
    # Setup Figure
    fig, ax = plt.subplots(figsize=(8, 8), facecolor=BACKGROUND_COLOR)
    ax.set_facecolor(BACKGROUND_COLOR)
    
    # Hide axes
    ax.set_axis_off()
    
    # Set limits to center the heart
    ax.set_xlim(-18, 18)
    ax.set_ylim(-28, 14)

    # Initial plot elements
    line, = ax.plot([], [], color=HEART_COLOR, linewidth=3)
    fill = ax.fill([], [], color=HEART_COLOR, alpha=0)[0] # Start transparent
    
    # Text elements (start empty)
    text = ax.text(0, 0, "", ha='center', va='center', 
                   fontsize=22, fontname='Comic Sans MS', 
                   color=TEXT_COLOR, fontweight='bold')
    
    to_text = ax.text(0, -22, "", ha='center', va='center', 
                      fontsize=15, fontname='Comic Sans MS', 
                      color=TEXT_COLOR, fontweight='bold')
    
    from_text = ax.text(0, -26, "", ha='center', va='center', 
                        fontsize=15, fontname='Comic Sans MS', 
                        color=TEXT_COLOR, fontweight='bold')

    # Heart geometry
    t = np.linspace(0, 2 * np.pi, 1000)
    x_base, y_base = heart_function(t)
    
    # Animation phases
    # 0-100: Draw outline
    # 100-130: Fade in fill
    # 130-230: Typewriter text
    # 230+: Pulse
    
    def init():
        line.set_data([], [])
        fill.set_alpha(0)
        text.set_text("")
        to_text.set_text("")
        from_text.set_text("")
        return line, fill, text, to_text, from_text

    def animate(frame):
        # Phase 1: Draw Outline (0-100)
        if frame <= 100:
            current_t = t[:frame*10]
            x, y = heart_function(current_t)
            line.set_data(x, y)
            
            # Keep fill transparent
            fill.set_alpha(0)
            
        # Phase 2: Fade in Fill (100-130)
        elif frame <= 130:
            line.set_data(x_base, y_base)
            xy = np.column_stack((x_base, y_base))
            fill.set_xy(xy)
            
            # Linear fade in
            alpha = (frame - 100) / 30 * 0.3
            fill.set_alpha(alpha)
            
        # Phase 3 & 4: Typewriter Text & Pulse (130+)
        else:
            # Ensure full heart and fill
            line.set_data(x_base, y_base)
            xy = np.column_stack((x_base, y_base))
            fill.set_xy(xy)
            fill.set_alpha(0.3)
            
            # Typewriter effect
            text_frame = frame - 130
            
            # Main Message
            msg_len = len(MESSAGE)
            if text_frame < msg_len * 2: # Slow typing
                visible_chars = text_frame // 2
                text.set_text(MESSAGE[:visible_chars])
            else:
                text.set_text(MESSAGE)
                
            # To Message (starts after main message)
            to_start = msg_len * 2
            if text_frame > to_start:
                to_visible = (text_frame - to_start) // 2
                to_text.set_text(TO_MSG[:to_visible])
            
            # From Message (starts after To message)
            from_start = to_start + len(TO_MSG) * 2
            if text_frame > from_start:
                from_visible = (text_frame - from_start) // 2
                from_text.set_text(FROM_MSG[:from_visible])

            # Pulse effect (only after text starts appearing)
            scale = 1 + 0.03 * np.sin((frame - 130) * 0.1)
            x_scaled = x_base * scale
            y_scaled = y_base * scale
            line.set_data(x_scaled, y_scaled)
            xy_scaled = np.column_stack((x_scaled, y_scaled))
            fill.set_xy(xy_scaled)

        return line, fill, text, to_text, from_text

    # Create animation
    # Total frames: 100 (draw) + 30 (fill) + ~150 (text) + 50 (extra pulse) = ~330
    ani = FuncAnimation(fig, animate, init_func=init, 
                        frames=400, interval=20, blit=False)
    
    # Save animation
    print("Saving animation to valentine_v2.gif...")
    ani.save('valentine_v2.gif', writer='pillow', fps=50)
    print("Done! Open valentine_v2.gif to see the result.")

if __name__ == "__main__":
    create_animation()
