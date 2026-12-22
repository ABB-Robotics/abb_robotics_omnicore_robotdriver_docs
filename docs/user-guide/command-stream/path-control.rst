.. meta::
   :description: The OmniCore™ RobotDriver path control commands stopMove, startMove and clearPath:
                 stopping the robot on its path, resuming it, and discarding the path.

Path Control
============

The path is the sequence of moves that the robot has yet to execute: the move in progress and every
move after it. Path control stops, resumes or discards the whole path.

The Three Path Control Commands
-------------------------------

.. list-table::
   :header-rows: 1
   :widths: 18 16 46 20
   :class: wrap

   * - Command
     - RAPID
     - Effect
     - Returns
   * - ``stopMove()``
     - StopMove
     - Stops the robot on its path, and keeps the path.
     - At once
   * - ``startMove()``
     - StartMove
     - Resumes the path from where the robot stopped.
     - At once
   * - ``clearPath()``
     - ClearPath
     - Discards all unfinished moves from the driver queue, controller command buffer and planner
       path. Requires an active StopMove hold.
     - Once the path is cleared

Path control commands are priority commands. OmniCore™ RobotDriver sends them before the moves in
the motion queue, so they do not wait for the moves. See :doc:`command-execution`.

Stop and Resume
---------------

Stopping pauses the motion of the robot along the path. The path is kept, so the robot can later
resume from where it stopped.

Stopping is used, for example:

* To wait for a part to arrive on a conveyor.
* To hold the robot when a sensor value goes out of range. The path can then be resumed or
  cleared.

Two commands stop and resume the robot:

* ``stopMove()``: Stops the robot. The moves in the motion queue of RobotDriver are also kept.
* ``startMove()``: Resumes the path from where the robot stopped.

The following example stops the robot and then resumes it:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         robot.stopMove();   // Stop the robot on its path.
         robot.startMove();  // Resume the path.

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         robot.stop_move()   # Stop the robot on its path.
         robot.start_move()  # Resume the path.

While the robot is stopped:

* **Sequence state**: The controller reports **Stopped**. See :doc:`../controller-state`.
* **Waits**: A wait on a stopped move blocks the calling thread until the move is resumed or
  cleared. See :doc:`command-lifecycle`.
* **New moves**: A blocking motion call waits before it queues its move, until ``startMove()``
  completes. An asynchronous motion call queues its move, which stays stopped until
  ``startMove()``.

Clear the Path
--------------

Clearing discards a stopped path. It does not stop the robot. The discarded moves cannot be resumed.

Clearing is used, for example:

* To abandon a task when a part is missing.
* To recover after a failed move. See :doc:`command-errors`.

Call ``stopMove().get()`` before calling ``clearPath()``
(``stop_move().result()`` and ``clear_path()`` in Python). A StopMove hold must be active;
clearing fails otherwise, even if the robot is at a stop point.

``clearPath()`` discards all unfinished moves accepted before the call: moves still queued in
RobotDriver, moves already sent to the controller's command buffer, and moves in the planner path.
It preserves the StopMove hold.

Clearing resets the controller's command buffer and restores continuous CRobT subscriptions.
Existing read handles and callback registrations remain usable, but updates may briefly pause.

A move is cleared if it was submitted before ``clearPath()`` was called, and kept if it was
submitted later:

* **Moves submitted before the call**: Every unfinished move ends in the **Cleared** state. A wait
  on such a move throws ``CommandException``, including a blocking motion call that is still
  waiting. A blocking motion call still waiting to queue its move, for queue space or for the
  StopMove hold, never queues it, and the move's diagnostic reports this.
* **Moves submitted while clearing runs, or after it**: An asynchronous motion call waits until
  ``clearPath()`` returns, then queues the move. A blocking motion call waits until
  ``startMove()`` completes, then queues the move.
* **Moves passed a cancelled token**: The move is never queued, whenever it is submitted, and the
  call throws ``CommandCancelledError``. See :ref:`path-control-threads`.

A kept move stays stopped until ``startMove()``. Other commands and guidance entry throw
``InvalidCallError`` until clearing returns.

After it returns successfully:

* **Discarded moves**: Every discarded move is in the **Cleared** state.
* **Robot**: The robot stays stopped. Call ``startMove()`` before sending the next move.

.. warning::

   If clearing fails, the call raises an error; do not assume all moves were discarded.

An empty held buffer can report **Idle**, so ``getState().interrupted`` is not confirmation of the
StopMove hold. New moves remain stopped until ``startMove()``.

The following example stops the robot, clears the held path, then releases the hold for the next move:

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         robot.stopMove().get();
         robot.clearPath();  // Discard the stopped path.
         robot.startMove();  // Required before the next move.

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         robot.stop_move().result()
         robot.clear_path()  # Discard the stopped path.
         robot.start_move()  # Required before the next move.

.. _path-control-threads:

Abort Moves From Another Thread
-------------------------------

When thread A runs a sequence of moves and a supervisor, thread B, decides to abandon them, pass a
``CancelToken`` to each of those moves. Cancelling the token ends thread A's move call with
``CommandCancelledError``:

* **A move not yet queued**: It is never queued. This includes a move that is waiting to be queued.
* **A fine move that is running**: The call stops waiting. The move stays on the path until it is
  cleared.

``stopMove()`` holds blocking moves before they are queued until ``startMove()`` completes, so
thread A cannot add to the path while the robot is stopped. Asynchronous moves are queued and held.

Thread B aborts thread A's moves in this order:

1. **Stop**: ``stopMove()`` stops the robot on its path. Thread A's next blocking move waits.
2. **Cancel the token**: Thread A's move call throws ``CommandCancelledError``, and thread A leaves
   its cycle.
3. **Wait for thread A**: Once thread A has exited, no further moves of thread A can arrive.
4. **Clear**: ``clearPath()`` clears the moves thread A had already queued.
5. **Recover**: ``startMove()`` releases the hold. Thread B runs a recovery move, then starts thread
   A again with a new token.

Thread B clears the path only after thread A has exited, so no move of thread A can be
queued after the clear. ``cancel()`` on its own neither stops the robot nor removes queued moves.
A cancelled token stays cancelled.

.. tab-set::
   :sync-group: lang

   .. tab-item:: C++
      :sync: cpp

      .. code-block:: cpp

         // Thread A: repeats the cycle until thread B cancels the token.
         void runPickAndPlace(rd::Robot& robot, const rd::CancelToken& token)
         {
           try
           {
             while (true)
             {
               robot.moveL(kPrePickPose, rd::v1000, rd::z50, rd::tool0, rd::wobj0, token);
               robot.moveL(kPickPose, rd::v100, rd::fine, rd::tool0, rd::wobj0, token);
               closeGripper();
               // ...
             }
           }
           catch (const rd::CommandCancelledError&)
           {
             // Aborted: thread B restarts thread A.
           }
         }

         // Thread B: aborts the cycle, recovers, then restarts thread A.
         robot.stopMove().get();
         token.cancel();
         thread_a.join();
         robot.clearPath();
         robot.startMove().get();
         robot.moveL(kPrePickPose, rd::v100, rd::fine);  // Recovery move.
         token = rd::CancelToken{};
         thread_a = std::thread(runPickAndPlace, std::ref(robot), token);

   .. tab-item:: Python
      :sync: python

      .. code-block:: python

         # Thread A: repeats the cycle until thread B cancels the token.
         def run_pick_and_place(robot, token):
             try:
                 while True:
                     robot.move_l(PREPICK_POSE, rd.v1000, rd.z50, cancel_token=token)
                     robot.move_l(PICK_POSE, rd.v100, rd.fine, cancel_token=token)
                     close_gripper()
                     # ...
             except rd.CommandCancelledError:
                 pass  # Aborted: thread B restarts thread A.


         # Thread B: aborts the cycle, recovers, then restarts thread A.
         robot.stop_move().result()
         token.cancel()
         thread_a.join()
         robot.clear_path()
         robot.start_move().result()
         robot.move_l(PREPICK_POSE, rd.v100, rd.fine)  # Recovery move.
         token = rd.CancelToken()
         thread_a = threading.Thread(target=run_pick_and_place, args=(robot, token))
         thread_a.start()

Thread A uses ordinary blocking moves. A gripper action runs only after a fine move has completed
successfully, so the robot is at the expected position when it runs. The recovery move starts from
wherever the robot stopped, so it must be safe from any stop position on the cycle.

Only thread B calls ``stopMove()`` and ``startMove()``, so one thread owns each stop and its
release. If a call in thread B throws, the state of the path is unknown; end the application rather
than restart thread A. This is application-level coordination, not a safety stop.

The ``applications/crb_15000_5/threaded_path_abort`` example in ``omnicore_robotdriver_examples``
runs this pattern in C++ and Python.

.. _path-control-shutdown:

When the Robot Is Destroyed
---------------------------

When the ``Robot`` is destroyed, RobotDriver stops Position Guidance, stops the robot, and clears
the queued moves without resuming them.
Commands that have not completed are set to **Cleared** to release their waiters.

.. note::

   Destruction attempts to stop and discard motion, but cannot guarantee this if communication or
   cancellation fails. A Cleared response after destruction is not confirmation from the Robot
   Controller.
