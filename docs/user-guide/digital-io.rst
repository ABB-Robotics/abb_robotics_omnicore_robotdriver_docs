.. meta::
   :description: Digital I/O in OmniCore™ RobotDriver: reading and writing the digital signals of
                 the controller, their timing relative to motion, and how failures are reported.

Digital I/O
===========

Digital I/O reads and writes the digital signals of the controller. A signal is addressed by the
name it is configured under on the controller.

Digital I/O is used, for example:

* To open and close a gripper.
* To check a sensor, such as a part-present signal.

The Operations
--------------

.. list-table::
   :header-rows: 1
   :widths: 26 74
   :class: wrap

   * - Operation
     - Effect
   * - List the signals
     - Returns the inputs and the outputs configured on the controller. The list is read once, at
       connection.
   * - Read inputs
     - Returns the value of one input, or of several in one round-trip.
   * - Read outputs
     - Returns the value of one output, or of several in one round-trip.
   * - Write an output
     - Sets one output. Returns once the controller accepts the write. The signal changes shortly
       after.

Each operation completes before it returns, and works with both Command Stream and Position
Guidance.

* **Logical values**: If the system parameters of the controller invert a signal, writing true
  sets its physical channel to zero, and a zero channel reads as true.
* **Write rules**: An output in the list can still refuse a write, because of the access rules of
  the controller.

Timing with Motion
------------------

Digital I/O does not queue behind the moves, and is not synchronized with the motion. A write sent
right after a move takes effect at once, not when the robot reaches the target.

.. important::

   To set an output at a point in the motion, wait until the move is done before writing it.

.. tip::

   For an example, see :doc:`../examples/digital-io/output-after-move`.

Errors
------

An operation that fails throws an exception:

.. list-table::
   :header-rows: 1
   :widths: 20 52 28
   :class: wrap

   * - Operation
     - Fails when
     - Throws
   * - Read inputs or outputs
     - A signal does not exist, is of the other kind, or is in an invalid state, or the robot is not
       connected.
     - ``DigitalIoError``
   * - Write an output
     - The signal does not exist or is an input, the controller refuses the write, or the robot is
       not connected.
     - ``DigitalIoError``
   * - List the signals
     - The robot is not connected.
     - ``NotConnectedError``

An invalid signal is never read as a low value. The message of ``DigitalIoError`` says why the read
or write failed.

.. rubric:: Limitations

* Only digital signals are supported. Analog and group signals are not.
* Only outputs can be written.

See also the :ref:`limitations that apply to every feature <limitations>`.
