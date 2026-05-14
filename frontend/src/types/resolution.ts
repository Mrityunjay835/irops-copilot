export interface ActionItem {
  priority: string
  action: string
}

export interface ResolutionPlan {
  severity: string
  summary: string
  affected_passengers: number
  escalation_level: string
  compensation_required: boolean
  recommended_actions: ActionItem[]
}