# lsr — LibreSat Rotator head software

Tracking engine, Hamlib-compatible `rotctld`, mobile web UI and Doppler CAT control (Yaesu FTX-1, any Hamlib radio, OpenGD77 tools) for the LSR-1 rotator.

    pip install .
    lsr run --sim        # http://localhost:8080 with a simulated rotator

See ../docs/SOFTWARE.md for installation on a Raspberry Pi and all features.

## Controller status and interoperability

Automatic tracking requires a controller status reply with a finite azimuth and elevation. If the reply is lost, the host cancels the target, attempts a stop over the serial link, and reports the fault in the web UI. Select the target again after restoring the link. With the serial link disconnected, verify the physical stop independently.

The [SARCTRAC Mk1](https://www.sarcnet.org/sarctrac-mk1.html) documents operator-controlled startup and stop. [SARCTRAC Mk2](https://www.sarcnet.org/sarctrac-mk2.html) adds calibration controls and cable unwind. See [Mk3](https://www.sarcnet.org/sarctrac-mk3.html), [Mk4](https://www.sarcnet.org/sarctrac-mk4.html) and [Mk5](https://www.sarcnet.org/sarctrac-mk5.html) for dedicated links, mount construction and physical limits. [SARCTRAC Earth](https://www.sarcnet.org/sarctrac-earth.html) lists Hamlib Easycomm II and Hamlib NET. [SARCTRAC Space](https://www.sarcnet.org/sarctrac-space.html) and the [Deep Space Ground Station](https://www.sarcnet.org/deep-space-ground-station.html) use spacecraft ephemerides and are references for deep-space reception.
