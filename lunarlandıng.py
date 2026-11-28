# Lunar Landing Simulation
# Ecrin Elif Gün

# Parameters
g = 1.62
h0 = 105

# Variables
time = 0
risk_steps = 0
first_landing_time = None
first_dangerous_speed_time = None
min_height = h0

print("--- Lunar Landing Simulation ---")

# Loop And Calculations
while time <= 15:
    h = h0 - (0.5 * g * (time ** 2))
    
    if h < 0:
        h = 0
        
    if h < min_height:
        min_height = h
        
    v = g * time
    
    # State Classification
    if h > 50:
        state = "Safe"
    elif 10 < h <= 50:
        state = "Descent"
    elif 0 < h <= 10:
        state = "Critical"
        risk_steps = risk_steps + 1
    else:
        state = "Landing"
        if first_landing_time is None:
            first_landing_time = time
            
    warning = ""
    if v > 15:
        warning = " -> Dangerous speed!"
        if first_dangerous_speed_time is None:
            first_dangerous_speed_time = time
            
    print("t:", time, "s | h:", round(h, 2), "m | State:", state + warning)
    time = time + 1

# Final Result Analysis
print("")
print("--- ANALYSIS RESULTS ---")

if first_landing_time is not None:
    print("First Landing Time:", first_landing_time, "seconds")
else:
    print("First Landing Time: Not reached")

print("Minimum Height:", round(min_height, 2), "meters")
print("Steps in Critical Zone:", risk_steps)

if first_dangerous_speed_time is not None:
    print("First Dangerous Speed:", first_dangerous_speed_time, "seconds")