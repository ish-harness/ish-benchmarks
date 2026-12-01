import { createComplexityLimitRule } from 'graphql-validation-complexity';
const rules = [createComplexityLimitRule(1000, { onCost: (cost) => console.log('Cost:', cost) })];