# Just Natsuki has no submod framework of its own, so this provides the part of
# the one of Monika After Story that the updater needs. Submods register here:
#
# init -990 python:
#     store.jn_submod_utils.Submod(
#         author="Your Name",
#         name="Your Submod Name",
#         description="A short description.",
#         version="1.0.0"
#     )

init -999 python in jn_submod_utils:
    import os
    import datetime

    # every registered submod, by its name
    submod_map = dict()

    _log_file = None

    def writeLog(message):
        """
        Writes a line to log/submod_log.txt

        IN:
            message - the text to write
        """
        global _log_file

        if _log_file is None:
            log_dir = os.path.join(renpy.config.basedir, "log")
            if not os.path.exists(log_dir):
                os.makedirs(log_dir)

            _log_file = renpy.renpy.log.open("log/submod_log", append=True, flush=True)

        _log_file.write("[{0}] {1}".format(datetime.datetime.now(), message.strip()))

    def compareVersionLists(current, other):
        """
        Compares two versions given as lists of int, so [1, 2] equals [1, 2, 0]

        IN:
            current - list of int
            other - list of int

        OUT:
            1 if current is greater than other
            0 if they are the same
            -1 if current is less than other
        """
        length = max(len(current), len(other))

        return cmp(
            list(current) + [0] * (length - len(current)),
            list(other) + [0] * (length - len(other))
        )

    class Submod(object):
        """
        A submod installed in the game

        PROPERTIES:
            author - who made it
            coauthors - list of other people who made it
            name - unique name of the submod
            description - short description, may use Ren'Py text tags
            version - version string, like "1.0.0"
            dependencies - dict of submod name to (min version, max version),
                either version can be None
            settings_pane - name of a screen shown under the submod in the
                submods menu, or None
        """
        def __init__(
            self,
            author,
            name,
            description="",
            version="0.0.0",
            dependencies=None,
            settings_pane=None,
            coauthors=None
        ):
            self.author = author
            self.coauthors = coauthors if coauthors is not None else list()
            self.name = name
            self.description = description
            self.version = version
            self.dependencies = dependencies if dependencies is not None else dict()
            self.settings_pane = settings_pane

            if name in submod_map:
                writeLog("Submod '{0}' had already been registered. Ignoring.".format(name))
                return

            submod_map[name] = self

    def isSubmodInstalled(name):
        """
        Checks if a submod with this name is registered

        IN:
            name - name of the submod

        OUT:
            True if it is, False otherwise
        """
        return name in submod_map
