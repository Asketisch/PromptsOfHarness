<!--
source_module: "/$bunfs/root/chunk-vh63a1m4.js"
ccVersion: "2.1.337"
-->
@internal More directories that Claude can access, in the same shape as the SDK `additionalDirectories` option, so that the launch command line does not grow with them. Read only by a CLI launched with --await-initialize and --initialize-fields=additionalDirectories. It applies them as it applies one --add-dir for each entry. It exits with code 1 when the field is missing or is not a list of strings; a folder that does not exist is passed over. Without those flags, on a repeated initialize, or over a remote session transport the field sets nothing; additional_directories_applied in the response reports whether this list is the one taken at launch.
