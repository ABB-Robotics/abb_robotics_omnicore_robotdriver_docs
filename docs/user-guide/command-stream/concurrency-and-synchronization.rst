.. meta::
   :description: Which OmniCore™ RobotDriver calls block the calling thread, the order in which
                 commands run, and how the external application synchronizes with robot motion.

Concurrency and Synchronization
===============================

OmniCore™ RobotDriver runs commands asynchronously to the external application. This page describes
which calls block the calling thread, the order in which commands run, and how the application
synchronizes with robot motion.

Blocking Calls
--------------

These calls block the calling thread:

.. list-table::
   :header-rows: 1
   :widths: 35 65
   :class: wrap

   * - Call
     - Blocks until
   * - ``moveL()``, ``moveJ()``, ``moveAbsJ()``, ``moveAbsL()``
     - A blended move is admitted into the controller's planner. A fine move completes
       successfully. When the backpressure limit is reached, either first waits for room in the
       queue. While the RAPID program is stopped, either waits until it runs again.

       Before it is queued, the move also waits while ``clearPath()`` runs, and from
       ``stopMove()`` until ``startMove()`` completes. A cancelled ``CancelToken`` ends any of
       these waits.
   * - ``clearPath()``
     - The path is cleared.
   * - ``cRobT()``
     - The position is read. It does not wait for queued moves.
   * - ``CommandFuture::wait_for_active()``
     - The command is in the **Active** state or in a final state.
   * - ``CommandFuture::get()``
     - A success, failure or cancellation outcome is available.

These calls return at once:

.. list-table::
   :header-rows: 1
   :widths: 35 65
   :class: wrap

   * - Call
     - Returns
   * - ``asyncMoveL()``, ``asyncMoveJ()``, ``asyncMoveAbsJ()``, ``asyncMoveAbsL()``
     - The future, even when the backpressure limit is reached. While ``clearPath()`` runs, the
       call first waits for it to return.
   * - ``stopMove()``, ``startMove()``
     - The future. RobotDriver sends the command ahead of queued moves.
   * - ``startCRobT()``
     - The future, whose ``current()`` receives each new reading.
   * - ``stopCRobT()``
     - Nothing. The read ends with a final reading.

Order of Commands
-----------------

RobotDriver orders a command by its type:

* **Motion commands**: The motion queue, in the order of submission. See
  `Order of Motion Commands`_.
* **Path control and position reads**: The priority queue, sent ahead of queued moves.
* **Digital I/O**: No queue. RobotDriver reads or writes the signal when called.

.. figure:: ../../_static/img/command-order-cycle.svg
   :alt: Each cycle, every 10 ms, RobotDriver checks for a priority command and sends the next
         one if there is one. Otherwise, it checks for a motion command and sends the next one if
         there is one. Otherwise, it sends no command. The controller replies with the state of
         each command, and the next cycle starts.
   :width: 100%
   :align: center

   Which command RobotDriver sends in each cycle.

Order of Motion Commands
------------------------

Moves run in the order in which they enter the motion queue:

* **One thread**: The order of the calls in the source code.
* **Several threads**: The order in which the calls are made.

.. figure:: ../../_static/img/command-order-sync.svg
   :alt: One thread calls moveL(A), moveL(B) and moveL(C), and the moves enter the motion queue in
         that order. With two threads, thread 1 calls moveL(A), thread 2 calls moveL(B), and thread
         1 then calls moveL(C). The moves enter the motion queue in the same order.
   :width: 100%
   :align: center

   Moves from one thread and from two threads.

An asynchronous move does not block at the backpressure limit:

* **One thread**: The move still enters the motion queue in the order of the calls.
* **Several threads**: The move can get ahead of a ``moveL()`` that another thread made earlier and
  that is still blocked.

.. figure:: ../../_static/img/command-order-async.svg
   :alt: With one thread, the motion queue holds moveL(A), moveL(B) and moveL(C) at the
         backpressure limit, and asyncMoveL(D) and asyncMoveL(E) enter after moveL(C), in that
         order. With two threads, thread 1 calls moveL(D) and is blocked. Thread 2 calls
         asyncMoveL(E), which enters the queue at once. After moveL(A) and moveL(B) reach a final
         state, moveL(D) returns and enters the queue after asyncMoveL(E).
   :width: 100%
   :align: center

   Asynchronous moves from one thread and from two threads.

With one thread:

1. The motion queue is at the backpressure limit. ``asyncMoveL(D)`` does not block, and the move
   enters the motion queue after ``moveL(C)``.
2. ``asyncMoveL(E)`` does not block either, and the move enters the motion queue after
   ``asyncMoveL(D)``.

With two threads:

1. **Thread 1** calls ``moveL(D)``. The backpressure limit is reached, so the call blocks the
   thread.
2. **Thread 2** calls ``asyncMoveL(E)``. The call does not block, and the move enters the motion
   queue.
3. Earlier moves, here ``moveL(A)`` and ``moveL(B)``, reach a final state.

   * The number of outstanding moves is now below the limit.

4. ``moveL(D)`` enters the motion queue after ``asyncMoveL(E)``.
5. ``moveL(D)`` returns, and **Thread 1** continues to its next statement.

To abort the moves of one thread from another thread, see
:ref:`path-control-threads`.

Waiting for a Command
---------------------

Most calls return control to the application before the controller has acted on the command. The
application continues with the statement after the call while the command is still queued or
executing. See `Blocking Calls`_ for the calls that block.

To synchronize with a command, wait on its future:

* ``wait_for_active()`` blocks until the command is executing, in the **Active** state, or in a final
  state.
* C++ ``get()`` and Python ``result()`` block until the outcome is available. They return only for
  success and throw or raise for failure and cancellation.
* C++ ``wait()``, ``wait_for()`` and ``wait_until()`` wait for readiness without inspecting the
  outcome. Call ``get()`` afterward to establish success.

.. note::

   See :doc:`command-lifecycle` for the states a command goes through.

For example, to set an output after a move has completed:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         // Move to the pick position, stopping at the target.
         // A fine move returns only after successful completion.
         robot.moveL(pick, rd::v100, rd::fine);
         robot.writeDigitalOutput("<gripper-output>", true);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # Move to the pick position, stopping at the target.
         # A fine move returns only after successful completion.
         robot.move_l(pick, rd.v100, rd.fine)
         robot.write_digital_output("<gripper-output>", True)

``<gripper-output>`` is the name of the output, as it is configured on the controller.

.. _waiting-with-a-timeout:

Waiting With a Timeout
----------------------

Without a timeout, ``get()`` or ``result()`` can block indefinitely, for example when a
FlexPendant stop leaves a move unfinished. Use the asynchronous move when the application needs a
deadline:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         auto move = robot.asyncMoveL(target, rd::v100, rd::fine);
         if (move.wait_for(std::chrono::seconds(30)) == std::future_status::timeout) {
           // The move did not finish within 30 s.
         } else {
           move.get();  // Establish success; may throw.
         }

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         move = robot.async_move_l(target, rd.v100, rd.fine)
         try:
             move.result(timeout=30)
         except TimeoutError:
             # The move did not finish within 30 s.
             ...

In Python, Ctrl+C also interrupts a wait.
