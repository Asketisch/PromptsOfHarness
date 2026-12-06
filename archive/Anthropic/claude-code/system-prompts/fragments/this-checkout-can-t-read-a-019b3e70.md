<!--
source_module: "/$bunfs/root/chunk-6wgn8msk.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "h"
  - var_1: "h"
  - var_2: "FF()"
  - var_3: "h"
  - var_4: "FF()"
  - var_5: "h"
-->
this checkout can't read a .gitattributes file that git tracks: it is missing here, as a sparse checkout leaves it, or it is a link, too large or under a name that can't be looked up. git merge would then go by git's stored copy of that file, which the check before a merge can't see. git could then match up moved files differently and change files that nothing has checked, so this merge is the user's. Tell them these steps once. They run /steward stop, since the watch starts Claude again by itself, and stop any commands Claude is still running here, in any session, before they run git themselves. They read what the merge brings first (git diff HEAD...${var_0}). They can then merge ${var_1} in this checkout, in a terminal of their own and with git's hooks off (git ${var_2} merge ${var_3}). If the merge stops on a conflict, they finish it with hooks off too (git ${var_4} commit). They read what it really changed (git diff ORIG_HEAD) before they push or let Claude run anything more here. If a sparse checkout left the file out, widening the checkout ends this refusal: git ls-files -t ":/*.gitattributes" marks each file left out with S. Once they have merged ${var_5} or widened the checkout, they run /steward again. Don't try this merge again until then
