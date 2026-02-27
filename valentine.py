import time

def draw_heart():
    # The message to display inside or around the heart
    message = "  HAPPY VALENTINE'S DAY!  "
    
    for y in range(15, -15, -1):
        line = ""
        for x in range(-30, 30):
            # The heart equation
            if ((x * 0.05)**2 + (y * 0.1)**2 - 1)**3 - (x * 0.05)**2 * (y * 0.1)**3 <= 0:
                # Fill the heart with characters from the message
                line += message[(x - y) % len(message)]
            else:
                line += " "
        print(line)
        time.sleep(0.05) # Adds a "drawing" animation effect

if __name__ == "__main__":
    draw_heart()