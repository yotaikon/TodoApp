// Todo项目类型定义
export interface Todo {
  id: number;
  title: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

// 创建Todo的请求类型
export interface TodoCreate {
  title: string;
}

// 更新Todo的请求类型
export interface TodoUpdate {
  title?: string;
  completed?: boolean;
}

// API响应类型
export interface ApiResponse<T> {
  success: boolean;
  data: T;
  total?: number;
}

export interface MessageResponse {
  success: boolean;
  message: string;
}

// 筛选状态类型
export type FilterStatus = 'all' | 'completed' | 'pending'; 