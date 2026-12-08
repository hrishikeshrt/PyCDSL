.. highlight:: shell

============
Installation
============

PyCDSL requires Python 3.12 or later. Use a virtual environment to keep its
dependencies separate from other Python installations.

Stable release
--------------

To install PyCDSL, run this command in your terminal:

.. code-block:: console

    $ python3.12 -m venv .venv
    $ .venv/bin/python -m pip install PyCDSL

Compatible cmd2 2.x and Brotli decoding support are installed automatically.

This is the preferred method to install PyCDSL, as it will always install the most recent stable release.

If you don't have `pip`_ installed, this `Python installation guide`_ can guide
you through the process.

.. _pip: https://pip.pypa.io
.. _Python installation guide: http://docs.python-guide.org/en/latest/starting/installation/


From sources
------------

The sources for PyCDSL can be downloaded from the `Github repo`_.

You can either clone the public repository:

.. code-block:: console

    $ git clone https://github.com/hrishikeshrt/PyCDSL.git

Or download the `tarball`_:

.. code-block:: console

    $ curl -OJL https://github.com/hrishikeshrt/PyCDSL/tarball/master

Once you have a copy of the source, you can install it with:

.. code-block:: console

    $ python3.12 -m venv .venv
    $ .venv/bin/python -m pip install .


.. _Github repo: https://github.com/hrishikeshrt/PyCDSL
.. _tarball: https://github.com/hrishikeshrt/PyCDSL/tarball/master
