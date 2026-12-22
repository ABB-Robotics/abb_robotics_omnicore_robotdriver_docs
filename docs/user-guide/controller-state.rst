.. meta::
   :description: The controller state in OmniCore™ RobotDriver: the controller mode, the drive
                 power, the sequence state, and the EGMC activation.

Controller State
================

The controller state describes what the controller is doing: its operating mode, whether the drives
are on, whether a command is executing, and whether EGMC is activated.

The controller sends the state to OmniCore™ RobotDriver with every command exchange, and every
100 ms while Position Guidance runs. RobotDriver keeps the latest state, which a client receives
in one of two ways:

* **Read**: Read the latest state at any time, without waiting.
* **Callback**: Register a callback, which is called with every update.

State Information
-----------------

The controller state has the following information.

.. list-table:: Controller mode
   :header-rows: 1
   :widths: 30 70
   :width: 100%
   :class: wrap

   * - Value
     - Meaning
   * - Manual Reduced Speed
     - Manual mode, with reduced speed.
   * - Manual Full Speed
     - Manual mode, with full speed.
   * - Auto RAPID
     - Automatic mode. RAPID owns the path planner.
   * - Auto EGMC
     - Automatic mode, and EGMC is activated.
   * - Unknown
     - The mode is not known, for example during startup or a change of mode.

.. list-table:: Power state
   :header-rows: 1
   :widths: 30 70
   :width: 100%
   :class: wrap

   * - Value
     - Meaning
   * - Motors Off
     - The drives are off.
   * - Motors On
     - The drives are on.

.. list-table:: Sequence state
   :header-rows: 1
   :widths: 30 70
   :width: 100%
   :class: wrap

   * - Value
     - Meaning
   * - Idle
     - No command is executing.
   * - Executing
     - A command is executing.
   * - Stopped
     - The motion is stopped, and waits to be started again. See
       :doc:`command-stream/path-control`.

.. list-table:: EGMC activation
   :header-rows: 1
   :widths: 30 70
   :width: 100%
   :class: wrap

   * - Value
     - Meaning
   * - Active
     - The RAPID program has activated EGMC, and is running.
   * - Program Stopped
     - The RAPID program has activated EGMC, but is stopped.
   * - Inactive
     - EGMC is not activated. The program has not run ``EGMCActivate``, or has deactivated EGMC.

.. note::

   A recent controller state does not mean that the connection is still up.

.. _controller-state-program:

EGMC Activation
---------------

A RAPID program activates EGMC. A program stop pauses motion without deactivating EGMC. See
:doc:`../getting-started/system-setup/controller`. The EGMC activation changes how the controller
handles commands and Position Guidance:

.. list-table::
   :header-rows: 1
   :widths: 22 46 32
   :class: wrap

   * - EGMC activation
     - Commands
     - Position Guidance
   * - Active
     - Run in order.
     - Can run.
   * - Program Stopped
     - New commands are held. All commands are sent in order when the program runs again.
     - An existing run is paused and accepts references. It resumes when the program starts.
   * - Inactive
     - The command buffer is cleared. Pending and new commands fail with
       ``EgmcNotActivatedError``.
     - Stopped, and refused.

During a program stop, Position Guidance cannot be activated or started, but an existing run can be
stopped. See :doc:`position-guidance/lifecycle` for pause and resume behavior.

The program deactivates EGMC when the program pointer is moved to ``main``, when it runs
``EGMCActivate \Off``, or when the controller is restarted with a P-start.

While the program is stopped, the controller still returns the state on every exchange.
