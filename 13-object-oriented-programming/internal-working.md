# Object Model Internals

Attribute lookup can involve instance dictionaries, class dictionaries, descriptors and the MRO. Functions stored on classes implement descriptor behavior and bind instances as methods. Data descriptors generally take precedence over instance attributes. super() follows the class's MRO rather than simply naming a parent.

CPython object layout, slot offsets and allocation details are implementation-specific. The portable contract is the data model and documented descriptor/MRO semantics.

References: [Data model](https://docs.python.org/3.12/reference/datamodel.html), [Classes tutorial](https://docs.python.org/3.12/tutorial/classes.html), [dataclasses](https://docs.python.org/3.12/library/dataclasses.html).