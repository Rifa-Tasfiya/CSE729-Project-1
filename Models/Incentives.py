from InputsConfig import InputsConfig as p
from Models.Consensus import Consensus as c

class Incentives:

    """
	 Defines the rewarded elements (block + transactions), calculate and distribute the rewards among the participating nodes
    """
    def distribute_rewards():
        for height, bc in enumerate(c.global_chain):  # <<< CHANGED FOR TASK 04
            reward = p.Breward / (2 ** (height // p.HalvingInterval))   # <<< ADDED  FOR TASK 04
            for m in p.NODES:
                if bc.miner == m.id:
                    m.blocks += 1
                    m.balance += reward  # <<< CHANGED FOR TASK 04
                    tx_fee = Incentives.transactions_fee(bc)
                    m.balance += tx_fee


    def transactions_fee(bc):
        fee=0
        for tx in  bc.transactions:
            fee += tx.fee
        return fee
