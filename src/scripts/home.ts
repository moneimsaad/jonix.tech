import { header } from './header';
import { orderSim } from './order-sim';
import { webDemo, factoryDemo, ruleDemo } from './demos';
import { industries } from './industries';
import { brief } from './brief';

for (const init of [header, orderSim, webDemo, factoryDemo, ruleDemo, industries, brief]) init();
