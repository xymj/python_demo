from collections import defaultdict, deque
from typing import TYPE_CHECKING, Any, Dict, Generator, List, Optional, Tuple, Type, Union

in_degree: Dict[str, int] = defaultdict(int)

in_degree['a'] = 1
in_degree['b'] = 2
print(in_degree['cddd'])