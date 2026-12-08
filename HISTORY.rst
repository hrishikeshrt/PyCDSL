History
=======

Unreleased
----------

* Require Python 3.12 or later and update development/test configuration.
* Fix Cologne downloads using a PyCDSL User-Agent and Brotli-capable headers;
  add Brotli decoding, request timeouts and HTTP status checks (Issue `#30`_).
* Require requests_downloader 0.4.1 or later and compatible cmd2 2.x releases
  to avoid import failures with newer cmd2 APIs.
* Add offline HTTP and CLI regression tests; make live dictionary tests opt-in.

.. _`#30`: https://github.com/hrishikeshrt/PyCDSL/issues/30

0.9.0 (2022-04-27)
------------------

* Upgrade REPL Interface by migrating from :code:`cmd` to :code:`cmd2`. (Issue `#26`_)
* Persistent history, start-up script support, shortcuts, aliases, macros
* Output redirection
* Clipboard integration
* Update documentation
* Fix bugs (Issue `#25`_)

.. _`#25`: https://github.com/hrishikeshrt/PyCDSL/issues/25
.. _`#26`: https://github.com/hrishikeshrt/PyCDSL/issues/26


0.8.0 (2022-04-17)
------------------

* Add search mode support to all interfaces (Issue `#24`_)
* Uniformly follow lower case convention for CLI help mesages
* Update documentation
* Fix bugs

.. _`#24`: https://github.com/hrishikeshrt/PyCDSL/issues/24

0.7.0 (2022-03-17)
------------------

* Add the explicit REPL command :code:`search`
* Add a REPL command :code:`stats`
* Interpret arguments :code:`all` and :code:`none` to the REPL command :code:`use`
* Add :code:`lexicon_id` to :code:`Entry` class
* Add a placeholder for post-init hook in :code:`Entry`. If implemented, this will be run after :code:`__init__()` of :code:`Entry`
* Remove :code:`model_map` from :code:`CDSLDict` and add to :code:`CDSLCorpus`
* Add tests for lexicon initalization, download, setup, transliteration, iteration, getitem, stats, entry, dump
* Add credits to CDSL website
* Update documentation
* Fix bugs

0.6.0 (2022-02-14)
------------------

* Add :code:`__getitem__` method to :code:`CDSLCorpus` to access loaded dictionaries using `[]` operator with :code:`dict_id`
* Add :code:`__getitem__` method to :code:`CDSLDict` to access dictionary entries using `[]` operator with :code:`entry_id`
* Add unit tests and integration tests for :code:`pycdsl.utils`
* Add unit tests and integration tests for :code:`pycdsl.corpus`
* Update documentation
* Fix bugs

0.5.0 (2022-02-13)
------------------

* Add :code:`model_map` argument to :code:`CDSLDict.connect` for better customization
* Make :code:`CDSLCorpus` iterable (iterate over loaded dictionaries)
* Make :code:`CDSLDict` iterable (iterate over dictionary entries)
* Update documentation

0.4.0 (2022-02-12)
------------------

* Add ability to limit and offset the number of search results
* Add :code:`.to_dict()` method to :code:`Entry` class
* Add multi-dictionary :code:`.search()` from :code:`CDSLCorpus`
* Add support for multiple active dictionaries in REPL
* Improve code structure (more modular)
* Improve documentation formatting
* Update documentation
* Fix bugs

0.3.0 (2022-02-07)
------------------

* Functional CLI (console command) for dictionary search
* Integration of existing REPL into the CLI. (:code:`--interactive`)
* Extend transliteration support on Corpus, Dictionary, Search and Entry level
* Make the package Python 3.6 compatibile

0.2.0 (2022-02-05)
------------------

* Improve dictionary setup
* Add a function to dump data
* Add logging support
* Add transliteration support using :code:`indic-transliteration`

0.1.0 (2022-01-28)
------------------

* First release on PyPI.
