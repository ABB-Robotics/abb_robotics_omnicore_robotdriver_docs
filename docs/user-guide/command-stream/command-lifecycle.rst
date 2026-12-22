.. meta::
   :description: The states of an OmniCore™ RobotDriver command, what moves a command between them,
                 and how the external application reads the state and waits for it.

Command Lifecycle
=================

Each OmniCore™ RobotDriver command has a reusable future that reports the state of the command
until it reaches a final state. Most command calls return the future. The states
follow the command from the internal queue in RobotDriver to the end of its execution on the
controller. See :doc:`command-execution`.

States
------

Asynchronous Move
~~~~~~~~~~~~~~~~~

.. figure:: ../../_static/img/command-lifecycle-async-done.svg
   :alt: The external application calls asyncMoveL() with a fine endpoint and gets the future after
         the move is queued. The application blocks on get(). RobotDriver sends the move, and the
         controller replies every 10 ms, updating the future to Buffered, In planner, Active and
         Done. The wait then returns.
   :width: 100%
   :align: center

   An asynchronous move from submission to Done.

In this example:

1. ``asyncMoveL()`` (``async_move_l()`` in Python) adds the move to the motion queue in the
   **Queued** state and returns its future without waiting for planner admission or completion.
2. ``get()`` blocks the calling thread.
3. RobotDriver sends the move to the controller.
4. In each cycle, the controller replies with the state of the move, and RobotDriver updates the
   future. The move passes through the **Buffered**, **In planner** and **Active** states.
5. When the move completes, the future reaches the **Done** state, and ``get()`` returns.

Blended Move
~~~~~~~~~~~~

.. figure:: ../../_static/img/command-lifecycle-blended.svg
   :alt: The external application calls moveL() with a blended endpoint. The call blocks while the
         move is queued and sent to the controller. After the controller reports In planner, the
         call returns the future. The application can submit continuation moves while this move
         advances through Active to Done.
   :width: 100%
   :align: center

   An ordinary blended move follows the same lifecycle, but returns after planner admission.

In this example:

1. ``moveL()`` (``move_l()`` in Python) adds the move to the motion queue in the **Queued** state.
   The calling thread waits for planner admission.
2. RobotDriver sends the move to the controller.
3. The controller reports **Buffered**, then **In planner**, and RobotDriver updates the future.
4. Planner admission releases the call, which returns the future. The application can submit
   continuation moves without waiting for this move to finish.
5. The move advances through **Active** to **Done**. The returned future continues to track it.

The diagram shows a successful call. The move may have advanced beyond **In planner** by the time
the application resumes. Submit continuation moves before waiting for completion so the controller
can blend the path. See :doc:`command-execution` for submission gates and blending.

.. note::

   With a ``fine`` endpoint, ordinary ``moveL()`` waits for successful completion instead of
   returning after planner admission. Its returned future is already **Done**.
   ``asyncMoveL()`` does not wait for completion, even with ``fine``.

Command States
~~~~~~~~~~~~~~

A command is always in one of these states:

.. list-table::
   :header-rows: 1
   :widths: 20 70 10

   * - State
     - Meaning
     - Final
   * - :state:`Queued`
     - In the internal queue in RobotDriver. Not sent yet.
     -
   * - :state:`Buffered`
     - Accepted and buffered by the controller.
     -
   * - :state:`In planner`
     - In the path planner. Moves only.
     -
   * - :state:`Active`
     - Executing.
     -
   * - :state:`Stopped`
     - Stopped before it completed, and not continuing. Moves only.
     -
   * - :state:`Done`
     - The command completed.
     - Yes
   * - :state:`Cleared`
     - The command was removed before it completed.
     - Yes
   * - :state:`Error`
     - The command failed.
     - Yes

Final State
-----------

When a command reaches a final state, RobotDriver stops tracking it:

* Its state does not change again.
* Every readiness wait returns.
* ``get()`` returns only for **Done**. It throws ``CommandException`` for **Cleared**, and
  ``CommandError`` for **Error**.
* A move no longer counts toward the backpressure limit.

Each final state has a different outcome, and only **Done** means that the command completed:

.. list-table::
   :header-rows: 1
   :widths: 18 82
   :class: wrap

   * - State
     - Outcome
   * - :state:`Done`
     - The command completed. For a move with ``fine``, the robot stops at the target. With a zone
       such as ``z10``, the robot passes through the zone around the target and blends into the next
       move, without reaching the target.
   * - :state:`Cleared`
     - The command was removed before it completed. ``clearPath()`` clears the moves in the motion
       queue and in the path planner. Destroying the ``Robot`` also clears every command that has
       not reached a final state. See :ref:`path-control-shutdown`.
   * - :state:`Error`
     - The command failed. The controller refused it, or validation or execution failed, or
       RobotDriver could not send it. See :doc:`command-errors`.

.. note::

   Use ``fine`` for a move that must end at the target, for example before a gripper action.

Stopped State
-------------

The controller does not execute a move in the **Stopped** state, and the move does not advance to
its next state. If the robot is executing the move when it is stopped, the controller stops the
robot on its path. A move can be stopped while it is buffered, in the path planner or active.

``stopMove()`` stops the move, and ``startMove()`` resumes it from where it stopped:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         auto move = robot.asyncMoveL(target, rd::v100, rd::z10);

         robot.stopMove();   // The move reaches the Stopped state.
         // ...
         robot.startMove();  // The move returns to its previous state.

         move.get();

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         move = robot.async_move_l(target, rd.v100, rd.z10)

         robot.stop_move()   # The move reaches the Stopped state.
         # ...
         robot.start_move()  # The move returns to its previous state.

         move.result()

.. note::

   The **Stopped** state is not final. ``get()`` continues to block the calling thread while
   the move is stopped, until ``startMove()`` resumes the move or ``clearPath()`` clears it. See
   :doc:`path-control`.

.. figure:: ../../_static/img/command-lifecycle-async-stop-resume.svg
   :alt: A move reaches Active. stopMove() returns at once, and the controller replies that the
         move is Stopped. startMove() returns at once, the move returns to Active, and it later
         completes in Done.
   :width: 100%
   :align: center

   A move stopped and resumed.

In this example:

1. ``asyncMoveL()`` queues the move and returns its future. RobotDriver sends the move.
2. The controller replies in each cycle. The move reaches the **Buffered** state, and later the
   **Active** state.
3. ``stopMove()`` returns at once. RobotDriver sends StopMove ahead of any queued moves, and the
   move reaches the **Stopped** state.
4. ``startMove()`` returns at once. RobotDriver sends StartMove, and the move returns to the
   **Active** state.
5. The move completes in the **Done** state.

.. figure:: ../../_static/img/command-lifecycle-async-stop-clear.svg
   :alt: A move reaches Active. stopMove() returns at once, and the controller replies that the
         move is Stopped. clearPath() blocks the calling thread until the controller replies that
         the move is Cleared. Motion stays stopped until startMove().
   :width: 100%
   :align: center

   A move stopped and cleared.

In this example:

1. ``asyncMoveL()`` queues the move and returns its future. RobotDriver sends the move.
2. The controller replies in each cycle. The move reaches the **Buffered** state, and later the
   **Active** state.
3. ``stopMove()`` returns at once. RobotDriver sends StopMove ahead of any queued moves, and the
   move reaches the **Stopped** state.
4. After waiting for StopMove to complete, ``clearPath()`` blocks the calling thread.
   RobotDriver sends ClearPath, and the move reaches the
   **Cleared** state.
5. ``clearPath()`` returns. Motion stays stopped until ``startMove()``.

Reading the State
-----------------

The future provides the state of the command:

* ``state()`` returns the current state, without blocking.
* ``wait_for_active()`` blocks the calling thread until the command is in the **Active** state or in a
  final state.
* ``get()`` blocks the calling thread until the command is in a final state.

``get()`` returning normally proves that the command reached **Done**. Cancellation and command
failure are exceptions:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         auto move = robot.moveL(target, rd::v100, rd::z10);
         move.get();  // Throws if the move failed or was cleared.

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         move = robot.move_l(target, rd.v100, rd.z10)
         move.result()  # Raises if the move failed or was cleared.
