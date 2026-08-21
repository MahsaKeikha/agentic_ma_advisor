from AGENTS import deal_strategy_agent, financial_diligence_agent, valuation_agent, risk_agent, integration_agent
def run(ctx):
    return [a.run(ctx) for a in [deal_strategy_agent,financial_diligence_agent,valuation_agent,risk_agent,integration_agent]]
