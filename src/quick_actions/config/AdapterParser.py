from typing import Dict

from quick_actions.interface.container.ExecutorContainer import ExecutorContainer
from quick_actions.interface.container.LauncherContainer import LauncherContainer
from quick_actions.interface.container.PersistanceContainer import PersistanceContainer


class AdapterParser:
    def parse(self, data_dict: Dict):
        ports = (
            ("persistance", PersistanceContainer), 
            ("launcher", LauncherContainer),
            ("executor", ExecutorContainer)
        )

        for port_name, container in ports:
            conf_dict = data_dict.get(port_name)
            
            if conf_dict is None:
                conf_dict = {} 
            else:
                del data_dict[port_name]

            data_dict[port_name] = container.init_with_conf(conf_dict)
            