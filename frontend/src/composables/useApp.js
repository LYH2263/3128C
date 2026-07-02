import { inject } from 'vue'

export function useToast() {
  return inject('toast')
}

export function useNavigate() {
  return inject('navigate')
}

export function useModal() {
  return inject('modal')
}

export function useConfirm() {
  return inject('confirm')
}
