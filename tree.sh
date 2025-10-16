#!/bin/bash

# Run tree command excluding 'doc' and 'staticfiles' directories and save output to tree.txt
tree -I 'doc|staticfiles' > tree.txt
