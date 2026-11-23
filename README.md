# ultitube-d5-drive-mount-adapter

An adapter that mounts the [Aqua Computer ULTITUBE D5](https://shop.aquacomputer.de/Water-Cooling/Pumps-Accessories/Pumps-with-reservoirs/ULTITUBE-D5-100-reservoir-with-D5-PWM-pump::3848.html) to a 2.5-inch drive mounting position (SFF-8201).

```shellsession
$ uv run ultitube-d5-drive-mount-adapter out
```

![ultitube_drive_mount_adapter.png](ultitube_drive_mount_adapter.png)

The ULTITUBE D5 side is fastened with the rubber-sleeved screws and nuts included with the ULTITUBE D5, and the drive side with the 2.5-inch drive screws that ship with the PC case, which thread into the M3 tapped holes of the tabs.

The STEP and STL files carry the tapped holes as 2.5 mm tap drill holes. The PDF drawing specifies the M3 thread, so submit it to the fabricator together with the STEP file.

## Development

```shellsession
$ uv run mypy
$ uv run ruff check
$ uv run ruff format --check
```
