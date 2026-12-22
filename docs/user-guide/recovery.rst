.. meta::
   :description: Recovering from failures in OmniCore™ RobotDriver: after a failed command, a
                 Position Guidance stop or a lost connection.

Recovery
========

.. _recovery-failed-move:

After a Failed Move
-------------------

After a move fails:

1. Read the diagnostics to find the cause. See :doc:`command-stream/command-errors`.
2. If the remaining queued moves must not run, call ``stopMove()`` and wait for its completion,
   then call ``clearPath()``. Call ``startMove()`` before executing a new path.
3. Correct the move, and send it again.

The failed future stays failed. Each new command returns a new future.

.. _recovery-guidance-stop:

After Position Guidance Stops
-----------------------------

Check the guidance status with ``getStatus()`` (``get_status()`` in Python) and check the
controller for the cause. See :doc:`position-guidance/lifecycle` for the status values and
automatic stops.

.. warning::

   If guidance is **RAPID Paused**, restarting RAPID can resume motion towards the latest
   reference without another ``run()``. If the run must not resume, call ``stop()`` and confirm it
   succeeds before restarting RAPID.

**Stopped** means the run ended, but does not tell you whether the activation was kept:

* **Activation kept.** After a successful stop that retains the activation, correct the cause and
  call ``run()`` on the same guidance object. For a feedback watchdog stop, restore feedback first.
* **Activation lost.** If the controller deactivated guidance, for example after a reference
  timeout or motion supervision, resolve the cause and activate guidance again. Use the new
  guidance object for the next run. If EGMC itself was deactivated, restore EGMC before activating
  guidance. See :doc:`../getting-started/system-setup/controller`.

.. _recovery-connection-lost:

After the Connection Is Lost
----------------------------

If the EGMC command session is lost after ``connect()``, pending command results and subsequent
operations that require the connection raise ``ConnectionLostError``, a ``ConnectionException``.
A command still in the local queue was not sent. If a send was attempted but no final result came
back, the controller outcome is unknown. Results already confirmed are unchanged. This error
does not confirm that motion stopped.

1. Stop submitting commands through the old connection.
2. Verify the robot and controller state independently of the lost connection. A timeout does not
   cancel a command, and a **Cleared** result during teardown is not confirmation from the
   controller that the robot stopped. See :ref:`path-control-shutdown`.
3. Destroy the old ``Robot``. Once communication and controller readiness are restored, create a
   new ``Robot`` and call ``connect()``. Connecting resets the controller command buffer; the
   driver does not replay commands or resume guidance. If it fails, check
   :doc:`../getting-started/system-setup/controller` and :ref:`certificates-connection`.
4. Read the current robot state before requesting motion. Do not automatically resend a move whose
   outcome is unknown. To use Position Guidance again, activate it on the new ``Robot``.
