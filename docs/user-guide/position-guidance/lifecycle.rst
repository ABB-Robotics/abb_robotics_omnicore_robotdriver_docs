.. meta::
   :description: The lifecycle of Position Guidance in OmniCore™ RobotDriver: the guidance status,
                 activating, running and stopping guidance, a RAPID pause, and how guidance stops.

Guidance Lifecycle
==================

Activating Position Guidance returns a guidance object, for joint or pose references. The object
reports the status of guidance.

.. figure:: ../../_static/img/position-guidance-lifecycle.svg
   :alt: Five states. Not activated goes to Stopped when guidance is activated. Stopped goes to
         Pending with run(), and Pending goes to Running once the controller reports guidance
         running. When the RAPID program stops, Running goes to RAPID Paused, which goes back to
         Pending when the program starts. Pending, Running and RAPID Paused form a run in progress,
         which goes back to Stopped with stop() or after no feedback for 200 ms. After no reference
         for 1 s, or on motion supervision, Running goes to Not activated. When EGMC is deactivated,
         a run in progress goes to Not activated.
   :width: 100%
   :align: center

   The status of Position Guidance.

.. list-table::
   :header-rows: 1
   :widths: 20 62 18
   :width: 100%
   :class: wrap

   * - Status
     - Meaning
     - Takes references
   * - **Stopped**
     - Guidance is not running.
     - No
   * - **Pending**
     - ``run()`` was called, and the controller has not yet reported guidance running.
     - Yes
   * - **Running**
     - The controller reports guidance running. The references move the robot.
     - Yes
   * - **RAPID Paused**
     - The RAPID program is stopped. Guidance resumes when the program starts.
     - Yes

The guidance object is used in these steps:

* **Activate**: Sets the reference type, the frame and the limits, which stay until the next
  activation. The robot remains stationary. A new activation ends the previous guidance object,
  and any call on that object then throws ``InvalidCallError``.
* **Run**: ``run()`` ramps guidance in, so the robot does not jump. The references then move the
  robot.
* **Stop**: ``stop()`` ramps guidance out and keeps the activation, so a later ``run()`` starts
  guidance again.
* **Destroy**: Destroying the guidance object stops guidance. In Python, so does leaving its
  ``with`` block.

.. tip::

   To move the robot with Command Stream between two runs of guidance, see
   :doc:`../online-switching`.

RAPID Pause and Resume
----------------------

When the RAPID program stops, Position Guidance is paused, with the status **RAPID Paused**. When
the program starts again, guidance resumes towards the latest reference, without another ``run()``.

The run continues to accept references during the pause, but ``isRunning()`` (``is_running()`` in
Python) returns false.

.. warning::

   When the program starts, the robot moves towards the latest reference, without a call from the
   external application. Set a new reference during the pause, or call ``stop()`` to keep guidance
   from resuming.

After ``stop()``, a later ``run()`` throws ``RapidNotRunningError`` until the program is started.

.. _guidance-stops:

Automatic Stops
---------------

RobotDriver or the controller also stops Position Guidance in these cases:

.. list-table::
   :header-rows: 1
   :widths: 50 50
   :class: wrap

   * - Event
     - Leads to
   * - No feedback for 200 ms
     - **Stopped**
   * - Guidance does not start within 200 ms of ``run()``
     - **Stopped**
   * - No reference for 1 s
     - **Not activated**
   * - Motors Off
     - **Stopped**
   * - Motion supervision
     - **Not activated**
   * - EGMC deactivated: the program pointer moved to ``main``, ``EGMCActivate \Off`` or a P-start
     - **Not activated**

After a stop, the robot stays where it has reached, and does not return to where guidance started.

After a stop that leads to **Not activated**, a new activation is required. See
:ref:`recovery-guidance-stop` for how to recover.
