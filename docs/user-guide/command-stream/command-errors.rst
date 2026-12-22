.. meta::
   :description: How commands fail in OmniCore™ RobotDriver: CommandError, the diagnostics the
                 controller reports, their codes, and how to recover.

Command Errors
==============

A command error means that a command could not be carried out. The reason is reported as a
diagnostic, with a code and a text.

.. warning::

   A failed command does not stop the robot or cancel the other commands, so the queued moves
   continue. See :doc:`path-control` to stop them.

How a Command Fails
-------------------

A command fails when:

* **The controller rejects it**: For example, a move with an invalid speed, or a full command buffer.
* **EGMC is deactivated while it is pending**: The controller clears its command buffer. See
  :ref:`controller-state-program`.

In each case, the command ends in the **Error** state, and its diagnostic holds the reason. See
:ref:`errors-diagnostics`.

A blocking motion call to a blended endpoint waits until the controller has admitted the move into
its planner, so a rejection, such as for invalid zone data, is thrown by that call before the next
move is sent. An asynchronous motion call returns at once, and a rejection is reported only by its
future. The controller skips a rejected move and runs the moves already sent after it, so where
the order of moves matters, use blocking motion calls or check each future before sending the next
move.

A move can also fail after its call has returned: a blended move during motion, or an asynchronous
move. The next blocking motion call then throws ``PrecedingMoveFailedError`` before it sends its
own move, so that move is not sent. One error holds the futures of every
move that failed since the last such error, oldest first, and their states and diagnostics
describe the failures. Each failure is thrown once. ``clearPath()`` discards the failures that have
not been thrown yet. A failure caused by EGMC deactivation is not reported this way, as every later
move fails with ``EgmcNotActivatedError``.

.. note::

   **Stopped** is not final. **Cleared** is cancellation rather than a controller error, but
   ``get()`` and ``result()`` still report it as an unsuccessful outcome. They throw
   ``CommandException``, which is not a ``CommandError``. See :doc:`path-control`.

.. note::

   A call that is not allowed raises ``InvalidCallError`` at the call site without returning a
   future. ``NotConnectedError`` is a specific kind of ``InvalidCallError``.

How a Failure Is Reported
-------------------------

Once a command has failed, its future stays failed, even if the controller later reports a
different state.

The following calls return the failure:

* C++ ``state()`` and Python ``get_state()`` return **Error**.
* C++ ``progress()`` and Python ``get_progress()`` return the last progress.
* C++ ``diagnostics()`` and Python ``get_diagnostics()`` return optional diagnostics.

The following calls throw ``CommandError``, which holds the state and the diagnostics of the
failed command:

* **Result retrieval**: C++ ``get()`` and Python ``result()``.
* **Getters of a result**: For example, ``current()`` on a position read.
* **Blocking calls**: For example, ``cRobT()`` and ``clearPath()``, which wait for their commands
  before they return.

When the command failed because EGMC is not activated, these calls throw ``EgmcNotActivatedError``
instead. See :ref:`controller-state-program`.

When the EGMC command session is lost, pending command results raise ``ConnectionLostError``
instead. See :ref:`recovery-connection-lost`.

The following example waits for a move, and prints the diagnostics if it fails:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         #include <iostream>
         #include <omnicore_robotdriver/robot.h>

         namespace rd = omnicore_robotdriver;

         const rd::RobTarget target{{0.5f, 0.0f, 0.3f, 0.0f, 0.0f, 1.0f, 0.0f}};
         auto move = robot.asyncMoveL(target, rd::v100, rd::fine);

         try
         {
           move.get();
         }
         catch (const rd::CommandError& error)
         {
           std::cerr << "Move failed: " << error.what() << "\n";
           if (const auto& diagnostics = error.getDiagnostics())
           {
             std::cerr << diagnostics->code << " " << diagnostics->text << "\n";
           }
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         import pyomnicore_robotdriver as rd

         target = rd.RobTarget(rd.Pose(0.5, 0.0, 0.3, 0.0, 0.0, 1.0, 0.0))
         move = robot.async_move_l(target, rd.v100, rd.fine)

         try:
             move.result()
         except rd.CommandError as error:
             print(f"Move failed: {error}")
             diagnostics = move.get_diagnostics()
             if diagnostics is not None:
                 print(f"{diagnostics.code} {diagnostics.text}")

.. _errors-diagnostics:

Diagnostics
-----------

The controller can attach a diagnostic to any command that it answers. OmniCore™ RobotDriver
attaches its own diagnostic when a command fails before the controller can answer it. A diagnostic
holds two fields:

* **Code**: The diagnostic code, or 0 when no specific code is provided.
* **Text**: A description of the diagnostic, or empty when no message is provided.

Severity is derived from the code's thousands digit with ``severity()`` in C++ or the read-only
``severity`` property in Python.
If that digit is not 1, 2 or 3, including code 0, the accessor throws ``std::logic_error`` in C++
or raises ``RuntimeError`` in Python. The raw code and text remain accessible.

When a command has no diagnostic, the future's ``diagnostics()`` returns ``std::nullopt`` in C++
and ``get_diagnostics()`` returns ``None`` in Python.

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Severity
     - Meaning
   * - **Info**
     - A status update, not an error. Check the command state to see whether it is stopped or done.
   * - **Warning**
     - Something needs attention, but the command continues.
   * - **Error**
     - The command failed.

The code identifies the cause of the diagnostic. A code has four digits:

.. list-table::
   :header-rows: 1
   :widths: 22 22 56
   :class: wrap

   * - Digits
     - Meaning
     - Values
   * - First
     - Severity
     - | 1 Info
       | 2 Warning
       | 3 Error
   * - Second
     - Subject
     - | 0 General
       | 1 Command buffer
       | 2 Robot state
       | 3 Motion arguments
       | 9 OmniCore™ RobotDriver
   * - Third and fourth
     - Number
     - The number of the code within its subject

For example, code 3301 means that the speed is invalid:

* **First digit, 3**: Severity Error.
* **Second digit, 3**: Subject Motion arguments.
* **Third and fourth digits, 01**: The first code of that subject.

If the controller reports a code that has no named constant in the driver, its numeric value and
text are still available.

.. tip::

   To recover from a failed move or a lost connection, see :doc:`../recovery`.
