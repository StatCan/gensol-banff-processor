"""Wrapper class for calling the VerifyEdits Banff proc and processing the results for a Processor job step."""
from typing import ClassVar

import banff.exceptions
from banff import verifyed
from banff._log import log_levels

# Import must be absolute in order to ensure all modules reference the same global _c_handlers
import banffprocessor.processor_logger as plg
from banffprocessor.exceptions import MetadataError
from banffprocessor.metadata.models.verifyeditsspecs import Verifyeditsspecs
from banffprocessor.nls import _
from banffprocessor.procedures import factory
from banffprocessor.processor_data import ProcessorData

# Setup local log for processor module specifically
log_lcl = plg.get_processor_child_logger("verifyedits")

class VerifyEdits:
    """Implements the VerifyEdits Banff procedure as a `:class:banffprocessor.procedures.procedure_interface`."""

    registered_proc_names: ClassVar[list[str]] = ["verifyedits", "verify_edits", "verifyed"]

    @classmethod
    def execute(cls, processor_data: ProcessorData) -> int:
        """Execute the banff.verifyedits call, and returns the results."""
        # alias the param name to shorten references
        bp = processor_data
        job_step = bp.current_job_step

        verifyedit_specs: Verifyeditsspecs = None
        if job_step.specid is not None:
            verifyedit_specs = bp.metaobjects.get_specs_obj(Verifyeditsspecs, job_step.specid)
            if verifyedit_specs is None:
                msg = _("No VerifyEditSpecs records were found with specid {}.").format(job_step.specid)
                log_lcl.error(msg)
                raise MetadataError(msg)

        # Get the edit string
        if(job_step.editgroupid):
            proc_edits = bp.metaobjects.get_edits_string(job_step.editgroupid)
            if(not proc_edits):
                msg = _("EditGroupID {} was given but no edits were found under this ID.").format(job_step.editgroupid)
                log_lcl.error(msg)
                raise MetadataError(msg)
        else:
            msg = _("VerifyEdits requires a set of edits to work but no editgroupid was given for this job step.")
            log_lcl.error(msg)
            raise MetadataError(msg)

        # Form our Banff call
        try:
            banff_call = verifyed(
                # Not supposed to provide these as False, only True or None
                accept_negative=job_step.acceptnegative,
                extremal=verifyedit_specs.extremal if verifyedit_specs else None,
                imply=verifyedit_specs.imply if verifyedit_specs else None,
                edits=proc_edits or None,
                # We want everything captured while an input param configures the handlers which indirectly filter.
                trace=log_levels.NOTSET,
                # Note that capture=None will supress console output in new version so use False or omit
                logger=log_lcl,
                _BP_c_log_handlers=plg.get_c_handlers(),
            )
        except banff.exceptions.ProcedureCError as e:
            msg = _("An error occured during execution of this procedure.")
            log_lcl.exception(msg)
            return e.return_code # Get the return code from the exception

        return banff_call.rc

def register(factory: factory) -> None:
    """Register this procedure class in the Banff processor procedure factory."""
    factory.register(VerifyEdits.registered_proc_names, VerifyEdits)
