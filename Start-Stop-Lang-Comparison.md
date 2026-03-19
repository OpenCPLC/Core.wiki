Let's compare **start-stop** system implementations in **ST**, **LAD _(ladder logic)_**, and **ANSI C** using OpenCPLC libraries, considering two different mapping styles _(variable mapping and pointer mapping)_. If C code feels most readable and natural to you, you're probably on the right path 😃

# ⚙️ Start-Stop System ST

```st
PROGRAM main

VAR
  start_button: BOOL := FALSE;
  stop_button: BOOL := FALSE;
  motor_running: BOOL := FALSE;
END_VAR

start_button := I0.1
stop_button := I0.2
motor_running := Q0.1

IF stop_button THEN
  motor_running := FALSE;
ELSIF (start_button OR motor_running) THEN
  motor_running := TRUE;
END_IF

Q0.1 := motor_running

END_PROGRAM
```

# 🪜 Start-Stop System LAD

| LAD Classic                   | LAD Set/Reset                     |
| ----------------------------- | --------------------------------- |
| ![LAD-Classic](img/lader.png) | ![LAD-SetReset](img/lader-sr.png) |

# 💻 Start-Stop System ANSI C

## Variable Mapping

```c
bool start_button = false;
bool stop_button = false;
bool motor_running = false;

void loop(void)
{
  while(1) {
    start_button = DIN_State(&DI1);
    stop_button = DIN_State(&DI2);
    if(stop_button) {
      motor_running = false;
    }
    else if(start_button || motor_running) {
      motor_running = true;
    }
    DOUT_Preset(&RO1, motor_running);
    let();
  }
}
```

## Pointer Mapping

```c
DIN_t *start_button = &DI1;
DIN_t *stop_button = &DI2;
DOUT_t *motor_running = &RO1;

void loop(void)
{
  while(1) {
    if(DIN_Rise(stop_button)) {
      DOUT_Rst(motor_running);
    }
    else if(DIN_Rise(start_button)) {
      DOUT_Set(motor_running);
    }
    let();
  }
}
```