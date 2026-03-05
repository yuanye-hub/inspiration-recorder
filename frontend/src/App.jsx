import { useState, useEffect } from 'react'
import { inspirationAPI } from './api'
import './App.css'

function App() {
  const [inspirations, setInspirations] = useState([])
  const [types, setTypes] = useState([
    { value: 'background', label: '背景设定' },
    { value: 'character', label: '人设' },
    { value: 'quote', label: '金句' },
    { value: 'plot', label: '情节' },
    { value: 'scene', label: '场景' },
    { value: 'dialogue', label: '对话' },
    { value: 'other', label: '其他' }
  ])
  const [loading, setLoading] = useState(false)
  const [showForm, setShowForm] = useState(false)
  const [searchTerm, setSearchTerm] = useState('')
  const [filterType, setFilterType] = useState('')
  const [formData, setFormData] = useState({
    title: '',
    content: '',
    type: 'other',
    tags: ''
  })
  const [editingId, setEditingId] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    loadTypes()
    loadInspirations()
  }, [])

  const loadTypes = async () => {
    try {
      const response = await inspirationAPI.getTypes()
      if (response.data && response.data.types) {
        setTypes(response.data.types)
      }
    } catch (error) {
      console.error('加载类型失败:', error)
      // 使用默认类型，不影响使用
    }
  }

  const loadInspirations = async () => {
    setLoading(true)
    setError(null)
    try {
      const params = {}
      if (searchTerm) params.search = searchTerm
      if (filterType) params.type = filterType
      const response = await inspirationAPI.getAll(params)
      setInspirations(response.data)
    } catch (error) {
      console.error('加载灵感失败:', error)
      setError('无法连接到后端服务，请确保后端已启动')
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError(null)
    try {
      if (editingId) {
        await inspirationAPI.update(editingId, formData)
        alert('更新成功！')
      } else {
        await inspirationAPI.create(formData)
        alert('创建成功！')
      }
      setShowForm(false)
      setFormData({ title: '', content: '', type: 'other', tags: '' })
      setEditingId(null)
      loadInspirations()
    } catch (error) {
      console.error('保存失败:', error)
      const errorMsg = error.response?.data?.detail || '保存失败，请检查后端是否正常运行'
      alert(errorMsg)
    }
  }

  const handleEdit = (inspiration) => {
    setFormData({
      title: inspiration.title,
      content: inspiration.content,
      type: inspiration.type,
      tags: inspiration.tags || ''
    })
    setEditingId(inspiration.id)
    setShowForm(true)
  }

  const handleDelete = async (id) => {
    if (!confirm('确定要删除这条灵感吗？')) return
    try {
      await inspirationAPI.delete(id)
      loadInspirations()
    } catch (error) {
      console.error('删除失败:', error)
      alert('删除失败，请重试')
    }
  }

  const handleAutoTags = async () => {
    if (!formData.title && !formData.content) {
      alert('请先输入标题和内容')
      return
    }
    try {
      const response = await inspirationAPI.generateTags({
        title: formData.title,
        content: formData.content,
        type: formData.type
      })
      setFormData({ ...formData, tags: response.data.tags })
      alert('标签生成成功！')
    } catch (error) {
      console.error('生成标签失败:', error)
      alert('AI生成标签失败，请检查后端连接')
    }
  }

  const handleExpandContent = async () => {
    if (!formData.content) {
      alert('请先输入内容')
      return
    }
    if (!confirm('AI扩写会替换当前内容，是否继续？')) {
      return
    }
    try {
      const response = await inspirationAPI.expandContent({
        title: formData.title,
        content: formData.content,
        type: formData.type
      })
      setFormData({ ...formData, content: response.data.expanded_content })
      alert('内容扩写成功！')
    } catch (error) {
      console.error('扩写失败:', error)
      alert('AI扩写失败，请检查后端连接')
    }
  }

  useEffect(() => {
    loadInspirations()
  }, [searchTerm, filterType])

  return (
    <div className="app">
      <header className="header">
        <h1>💡 灵感记录助手</h1>
        <button className="btn-primary" onClick={() => setShowForm(!showForm)}>
          {showForm ? '取消' : '+ 新建灵感'}
        </button>
      </header>

      {error && (
        <div className="error-message">
          ⚠️ {error}
        </div>
      )}

      {showForm && (
        <div className="form-container">
          <h2>{editingId ? '编辑灵感' : '新建灵感'}</h2>
          <form onSubmit={handleSubmit}>
            <input
              type="text"
              placeholder="标题"
              value={formData.title}
              onChange={(e) => setFormData({ ...formData, title: e.target.value })}
              required
            />
            <div className="content-input-group">
              <textarea
                placeholder="内容"
                value={formData.content}
                onChange={(e) => setFormData({ ...formData, content: e.target.value })}
                required
                rows="6"
              />
              <button type="button" onClick={handleExpandContent} className="btn-expand">
                ✨ AI扩写
              </button>
            </div>
            <select
              value={formData.type}
              onChange={(e) => setFormData({ ...formData, type: e.target.value })}
            >
              {types.map(type => (
                <option key={type.value} value={type.value}>{type.label}</option>
              ))}
            </select>
            <div className="tags-input">
              <input
                type="text"
                placeholder="标签（用逗号分隔）"
                value={formData.tags}
                onChange={(e) => setFormData({ ...formData, tags: e.target.value })}
              />
              <button type="button" onClick={handleAutoTags} className="btn-secondary">
                AI生成标签
              </button>
            </div>
            <button type="submit" className="btn-primary">保存</button>
          </form>
        </div>
      )}

      <div className="filters">
        <input
          type="text"
          placeholder="🔍 搜索灵感..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="search-input"
        />
        <select
          value={filterType}
          onChange={(e) => setFilterType(e.target.value)}
          className="filter-select"
        >
          <option value="">全部类型</option>
          {types.map(type => (
            <option key={type.value} value={type.value}>{type.label}</option>
          ))}
        </select>
      </div>

      <div className="inspirations-grid">
        {loading ? (
          <p>加载中...</p>
        ) : inspirations.length === 0 ? (
          <p className="empty-message">还没有灵感记录，点击"新建灵感"开始吧！</p>
        ) : (
          inspirations.map(inspiration => (
            <div key={inspiration.id} className="inspiration-card">
              <div className="card-header">
                <span className="type-badge">
                  {types.find(t => t.value === inspiration.type)?.label || inspiration.type}
                </span>
                <div className="card-actions">
                  <button onClick={() => handleEdit(inspiration)} className="btn-icon">✏️</button>
                  <button onClick={() => handleDelete(inspiration.id)} className="btn-icon">🗑️</button>
                </div>
              </div>
              <h3>{inspiration.title}</h3>
              <p className="content">{inspiration.content}</p>
              {inspiration.tags && (
                <div className="tags">
                  {inspiration.tags.split(',').map((tag, i) => (
                    <span key={i} className="tag">{tag.trim()}</span>
                  ))}
                </div>
              )}
              <div className="card-footer">
                <small>{new Date(inspiration.created_at).toLocaleString('zh-CN')}</small>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default App

